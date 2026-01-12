from datetime import datetime
from .models import TodoItem
from .utils import console, error, success, print_tasks
from typing import Optional, List, TextIO
import os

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

def cmd_export_markdown(args, store):
    tasks = store.all()
    filtered_tasks = [task for task in tasks if args.show_done or not task.done]

    def format_task(task: TodoItem) -> str:
        # Create markdown checkbox line with optional details
        checkbox = "[x]" if task.done else "[ ]"
        line = f"- {checkbox} {task.text}"

        # Add optional metadata
        details = []
        if task.priority > 0:
            details.append(f"Priority: {task.priority}")
        if task.due:
            details.append(f"Due: {task.due}")
        if task.project:
            details.append(f"Project: {task.project}")
        if task.tags:
            details.append(f"Tags: {', '.join(task.tags)}")

        if details:
            line += f" _{' | '.join(details)}_"
        
        return line

    markdown_content = "\n".join(format_task(task) for task in filtered_tasks)

    if args.output:
        try:
            # Expand potential ~ or relative paths
            output_path = os.path.expanduser(args.output)
            with open(output_path, 'w') as f:
                f.write(markdown_content)
            success(f"Exported tasks to {output_path}")
        except IOError as e:
            error(f"Could not write to file: {e}")
            return 1
    else:
        # Print to stdout if no file specified
        print(markdown_content)

    return 0