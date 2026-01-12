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

    def export_to_markdown(self, output_path: str = None) -> str:
        """
        Export tasks to a markdown file.
        
        Args:
            output_path (str, optional): Path to save markdown file. 
                                         Defaults to ~/.pytodo/tasks.md if not provided.
        
        Returns:
            str: Path to the generated markdown file
        """
        if output_path is None:
            output_path = self.path.parent / "tasks.md"
        
        # Sort tasks by priority and track done/undone
        tasks = sorted(
            self.items.values(),
            key=lambda x: (-x.priority, x.created_at)
        )
        
        done_tasks = [t for t in tasks if t.done]
        undone_tasks = [t for t in tasks if not t.done]
        
        # Markdown generation
        markdown_content = "# Todo List\n\n"
        
        # Undone Tasks section
        markdown_content += "## Pending Tasks\n\n"
        for task in undone_tasks:
            markdown_content += self._format_task_markdown(task, checkbox=True)
        
        # Done Tasks section
        markdown_content += "\n## Completed Tasks\n\n"
        for task in done_tasks:
            markdown_content += self._format_task_markdown(task, checkbox=True, checked=True)
        
        # Write to file
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)
        
        return str(output_path)

    def _format_task_markdown(self, task: TodoItem, checkbox: bool = False, checked: bool = False) -> str:
        """
        Format a single task as a markdown list item.
        
        Args:
            task (TodoItem): Task to format
            checkbox (bool): Whether to use checkbox
            checked (bool): Whether checkbox is checked
        
        Returns:
            str: Markdown formatted task
        """
        # Checkbox prefix if needed
        prefix = "- [x] " if checkbox and checked else "- [ ] " if checkbox else "- "
        
        # Priority indicators
        priority_map = {0: "", 1: "🔥 ", 2: "‼️ "}
        priority_prefix = priority_map.get(task.priority, "")
        
        # Main task text
        line = f"{prefix}{priority_prefix}{task.text}"
        
        # Optional details
        details = []
        if task.project:
            details.append(f"*Project: {task.project}*")
        if task.due:
            details.append(f"*Due: {task.due}*")
        if task.tags:
            details.append(f"*Tags: {', '.join(task.tags)}*")
        
        if details:
            line += f" {' '.join(details)}"
        
        return line + "\n"