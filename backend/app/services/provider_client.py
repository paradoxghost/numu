from __future__ import annotations

import json
from pathlib import Path

from app.data.mock_data import generate_mock_provider_records


class ProviderClient:
    def __init__(self, path: str = "backend/app/data/provider_status.json") -> None:
        self.path = Path(path)

    def load_provider_records(self) -> list[dict]:
        if self.path.exists():
            return json.loads(self.path.read_text())
        records = generate_mock_provider_records()
        self.path.write_text(json.dumps(records, indent=2))
        return records
