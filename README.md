# Todo CLI

A simple, dependency-free command-line todo list written in Python.

## Usage

```bash
python todo.py add "learn Flask"
python todo.py list
python todo.py done 1
python todo.py remove 1
```

Tasks are stored in `todos.json` next to the script, so nothing else is required.

## Tests

```bash
pip install pytest
pytest
```

## License

[MIT](LICENSE)
