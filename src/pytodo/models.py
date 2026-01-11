from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Optional, List
import uuid

@dataclass
class TodoItem:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    text: str = ""
    done: bool = False
    priority: int = 0          # 0 = normal, 1 = high, 2 = urgent
    due: Optional[str] = None  # ISO date string or natural (kept as-is for now)
    project: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)