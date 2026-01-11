from datetime import datetime
from pathlib import Path
import json
from typing import List, Dict
from .models import TodoItem

class TodoStore:
    def __init__(self, path: str = "~/.pytodo/tasks.json"):
        self.path = Path(path).expanduser()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.items: Dict[str, TodoItem] = {}
        self._load()

    def _load(self):
        if not self.path.exists():
            return
        try:
            with self.path.open("r", encoding="utf-8") as f:
                data = json.load(f)
                for item_data in data.get("tasks", []):
                    item = TodoItem.from_dict(item_data)
                    self.items[item.id] = item
        except Exception as e:
            print(f"Warning: Could not load tasks: {e}. Starting empty.")

    def save(self):
        try:
            data = {"tasks": [item.to_dict() for item in self.items.values()]}
            with self.path.open("w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def add(self, item: TodoItem):
        self.items[item.id] = item
        self.save()

    def get(self, id: str) -> TodoItem | None:
        return self.items.get(id)

    def update(self, item: TodoItem):
        if item.id in self.items:
            self.items[item.id] = item
            item.updated_at = datetime.now().isoformat()
            self.save()

    def delete(self, id: str) -> bool:
        if id in self.items:
            del self.items[id]
            self.save()
            return True
        return False

    def all(self) -> List[TodoItem]:
        return sorted(
            self.items.values(),
            key=lambda x: (-x.priority, x.created_at)
        )

    def find_by_partial_id(self, partial: str) -> TodoItem | None:
        matches = [item for item in self.items.values() if item.id.startswith(partial)]
        return matches[0] if len(matches) == 1 else None