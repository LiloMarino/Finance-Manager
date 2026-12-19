from __future__ import annotations

from fastapi import APIRouter

from backend.features.backup.dto import BackupDTO
from backend.features.backup.service import backup_now, backup_status
from backend.features.providers import SettingsDep

router = APIRouter(prefix="/api/backup", tags=["backup"])


@router.get("")
def get_backup(config: SettingsDep) -> BackupDTO:
    return backup_status(config)


@router.post("")
def post_backup(config: SettingsDep) -> BackupDTO:
    """Tira um snapshot do banco agora, na pasta e com a rotação do start."""
    return backup_now(config)
