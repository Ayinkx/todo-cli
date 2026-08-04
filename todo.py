import argparse
import json
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(todos, file, indent=2)


def add_task(title):
    todos = load_todos()
    todos.append(
        {
            "id": len(todos) + 1,
            "title": title,
            "done": False,
            "created_at": datetime.now().isoformat(),
        }
    )
    save_todos(todos)
    print(f"Added task: {title}")


def list_tasks():
    todos = load_todos()
    if not todos:
        print("No tasks yet. Add one with 'python todo.py add <title>'.")
        return
    for todo in todos:
        status = "[x]" if todo["done"] else "[ ]"
        print(f"{status} {todo['id']}. {todo['title']}")


def complete_task(task_id):
    todos = load_todos()
    for todo in todos:
        if todo["id"] == task_id:
            todo["done"] = True
            save_todos(todos)
            print(f"Completed: {todo['title']}")
            return
    print("Task not found")


def remove_task(task_id):
    todos = load_todos()
    remaining = [todo for todo in todos if todo["id"] != task_id]
    if len(remaining) == len(todos):
        print("Task not found")
        return
    save_todos(remaining)
    print(f"Removed task {task_id}")


def main():
    parser = argparse.ArgumentParser(description="A simple command-line todo list")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="add a new task")
    add.add_argument("title")

    subparsers.add_parser("list", help="list all tasks")

    done = subparsers.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int)

    remove = subparsers.add_parser("remove", help="remove a task")
    remove.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.id)
    elif args.command == "remove":
        remove_task(args.id)


if __name__ == "__main__":
    main()
