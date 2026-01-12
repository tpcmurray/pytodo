import argparse
from .storage import TodoStore
from .commands import cmd_add, cmd_list, cmd_done, cmd_delete, cmd_export_markdown
from .utils import console

def main():
    parser = argparse.ArgumentParser(
        prog="pytodo",
        description="Simple colorful CLI todo manager"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("text", nargs="+", help="Task description")
    add_p.add_argument("-p", "--priority", type=int, default=0,
                       help="Priority 0-2 (higher = more urgent)")
    add_p.add_argument("-d", "--due", help="Due date (any string)")
    add_p.add_argument("--project", help="Project name")
    add_p.add_argument("--tags", help="Comma separated tags")
    add_p.set_defaults(func=cmd_add)

    # list
    list_p = subparsers.add_parser("list", aliases=["ls"], help="List tasks")
    list_p.add_argument("--all", "--show-done", action="store_true", dest="show_done",
                        help="Also show completed tasks")
    list_p.set_defaults(func=cmd_list)

    # done
    done_p = subparsers.add_parser("done", help="Mark task as done")
    done_p.add_argument("id", help="Task id (can be partial)")
    done_p.set_defaults(func=cmd_done)

    # delete
    del_p = subparsers.add_parser("delete", aliases=["rm"], help="Delete task")
    del_p.add_argument("id", help="Task id (can be partial)")
    del_p.set_defaults(func=cmd_delete)

    # export-md
    export_p = subparsers.add_parser("export-md", help="Export tasks to markdown")
    export_p.add_argument("-o", "--output", help="Output file path (optional)")
    export_p.add_argument("--all", "--show-done", action="store_true", dest="show_done",
                         help="Also export completed tasks")
    export_p.set_defaults(func=cmd_export_markdown)

    args = parser.parse_args()

    store = TodoStore()

    try:
        return args.func(args, store)
    except Exception as e:
        console.print(f"[red]Unexpected error:[/red] {e}")
        return 1

if __name__ == "__main__":
    main()