from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.app import create_app
from backend.config import settings
from backend.config.toml_settings import BackupConfig, DatabaseConfig
from backend.core.database.backup import snapshot
from backend.features.providers import get_settings


def _count_rows(path: Path) -> int:
    connection = sqlite3.connect(path)
    try:
        (count,) = connection.execute("SELECT COUNT(*) FROM t").fetchone()
        return count
    finally:
        connection.close()


def _seed(path: Path) -> None:
    connection = sqlite3.connect(path)
    with connection:
        connection.execute("CREATE TABLE t (v TEXT)")
        connection.executemany("INSERT INTO t VALUES (?)", [("a",), ("b",)])
    connection.close()


def test_snapshot_copies_database(tmp_path: Path) -> None:
    """O snapshot é um banco SQLite válido com os mesmos dados."""
    db_path = tmp_path / "finance.db"
    _seed(db_path)

    target = snapshot(db_path, tmp_path / "backups", keep=3)

    assert target is not None
    assert _count_rows(target) == 2


def test_rotation_keeps_most_recent(tmp_path: Path) -> None:
    """Com `keep=2`, sobram só os dois snapshots mais recentes."""
    db_path = tmp_path / "finance.db"
    _seed(db_path)
    backup_dir = tmp_path / "backups"

    targets = [snapshot(db_path, backup_dir, keep=2) for _ in range(4)]

    assert sorted(backup_dir.iterdir()) == targets[-2:]


def test_missing_database_yields_no_snapshot(tmp_path: Path) -> None:
    """Sem banco, não há snapshot nem pasta de backup."""
    assert snapshot(tmp_path / "nada.db", tmp_path / "backups", keep=3) is None
    assert not (tmp_path / "backups").exists()


@pytest.fixture
def backup_client(tmp_path: Path) -> TestClient:
    db_path = tmp_path / "finance.db"
    _seed(db_path)
    config = settings.model_copy(
        update={
            "database": DatabaseConfig(path=db_path),
            "backup": BackupConfig(dir=tmp_path / "backups", keep=2),
        }
    )
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: config
    return TestClient(app)


def test_backup_status_without_snapshots(backup_client: TestClient) -> None:
    """Sem nenhum snapshot na pasta, o último backup vem vazio."""
    response = backup_client.get("/api/backup")

    assert response.status_code == 200
    assert response.json() == {"last_at": None}


def test_backup_now_takes_snapshot(backup_client: TestClient, tmp_path: Path) -> None:
    """`POST /api/backup` grava um snapshot e o `GET` passa a devolver a hora dele."""
    taken = backup_client.post("/api/backup")

    assert taken.status_code == 200
    assert taken.json()["last_at"] is not None
    assert len(list((tmp_path / "backups").iterdir())) == 1
    assert backup_client.get("/api/backup").json() == taken.json()


def test_backup_now_keeps_rotation(backup_client: TestClient, tmp_path: Path) -> None:
    """O backup sob demanda segue a rotação do config: com `keep=2`, sobram dois."""
    for _ in range(3):
        backup_client.post("/api/backup")

    assert len(list((tmp_path / "backups").iterdir())) == 2


def test_backup_without_database_is_404(tmp_path: Path) -> None:
    """Sem o arquivo do banco, o backup responde 404 e não cria a pasta."""
    config = settings.model_copy(
        update={
            "database": DatabaseConfig(path=tmp_path / "nada.db"),
            "backup": BackupConfig(dir=tmp_path / "backups"),
        }
    )
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: config

    response = TestClient(app).post("/api/backup")

    assert response.status_code == 404
    assert not (tmp_path / "backups").exists()
