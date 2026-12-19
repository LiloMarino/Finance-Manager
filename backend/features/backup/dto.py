from __future__ import annotations

from datetime import datetime

from backend.core.dto import BaseDTO


class BackupDTO(BaseDTO):
    """Quando foi tirado o snapshot mais recente do banco, se há algum."""

    last_at: datetime | None
