"""O backup sob demanda: o mesmo snapshot do start, tirado com o app aberto."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from backend.config import Settings
from backend.core.database.backup import latest_snapshot, snapshot
from backend.core.errors import FinanceError
from backend.features.backup.dto import BackupDTO


class DatabaseNotFoundError(FinanceError):
    status = 404


def backup_status(config: Settings) -> BackupDTO:
    latest = latest_snapshot(config.database.path, config.backup.dir)
    return BackupDTO(last_at=_taken_at(latest) if latest else None)


def backup_now(config: Settings) -> BackupDTO:
    target = snapshot(config.database.path, config.backup.dir, config.backup.keep)
    if target is None:
        raise DatabaseNotFoundError(f"Banco não encontrado em {config.database.path}.")
    return BackupDTO(last_at=_taken_at(target))


def _taken_at(path: Path) -> datetime:
    return datetime.fromtimestamp(path.stat().st_mtime, UTC)
