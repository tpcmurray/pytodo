from datetime import datetime
from .models import TodoItem
from .utils import console, error, success, print_tasks
from typing import Optional

def cmd_add(args, store):
    text = " ".join(args.text)
    if not text:
        error("No task text provided")
        return 1

    item = TodoItem(
        text=text,
        priority=args.priority,
        due=args.due,
        project=args.project,
        tags=args.tags.split(",") if args.tags else []
    )
    store.add(item)
    success(f"Added task {item.id[:8]}: {text}")
    return 0

def cmd_list(args, store):
    tasks = store.all()
    print_tasks(tasks, show_done=args.show_done)
    return 0

def cmd_done(args, store):
    partial = args.id
    item = store.find_by_partial_id(partial)
    if not item:
        error(f"No unique task found for '{partial}'")
        return 1

    item.done = True
    store.update(item)
    success(f"Marked {item.id[:8]} as done: {item.text}")
    return 0

def cmd_delete(args, store):
    partial = args.id
    item = store.find_by_partial_id(partial)
    if not item:
        error(f"No unique task found for '{partial}'")
        return 1

    if store.delete(item.id):
        success(f"Deleted {item.id[:8]}: {item.text}")
        return 0
    error("Could not delete task")
    return 1

def cmd_export(args, store):
    try:
        output_path = store.export_to_markdown(args.output)
        success(f"Tasks exported to {output_path}")
        return 0
    except Exception as e:
        error(f"Failed to export tasks: {e}")
        return 1