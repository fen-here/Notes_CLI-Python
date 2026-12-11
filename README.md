# Simple Notes CLI

A beginner Python project for creating, listing, and viewing Markdown notes from a terminal. It uses only Python's standard library.

## Authorship and AI use

`main.py` was written by a human. AI was used only to find resources and learning materials for understanding Python and its libraries; it did not write the program code.

This README was created with AI assistance and reviewed against the current code. It demonstrates responsible AI use in a corporate Git workflow by being transparent about AI's role, describing the software accurately, and leaving human review and accountability in place.

## Run it

Open a terminal in the folder containing `main.py`:

```bash
python main.py
```

The program creates these folders relative to the current working directory:

```text
Notes/Config/config.json   # Display name; defaults to "user"
Notes/Notes/              # Markdown notes
```

## Commands

| Command | Action |
|---|---|
| `create` | Enter one line of note text and a filename. The program adds `.md`. |
| `edit` | Allows the user to edit a file specified and then saved to the `.md` file. |
| `tree` | List note filenames and timestamps. |
| `view` | Find a note by name and print it. Matching ignores capitalization. |
| `delete` | Deletes a file based on the name specified. |
| `exit` | Quit. |

## How the code works

The snippets are shortened to highlight the main ideas. See `main.py` for the complete code.

### Setup and configuration

`Path` represents the folders. `mkdir()` creates them if needed. The setup function loads the JSON display name or creates a default config file.

```python
notes_dir.mkdir(parents=True, exist_ok=True)
config_dir.mkdir(parents=True, exist_ok=True)

config_path = config_dir / "config.json"
if config_path.is_file():
    with open(config_path, "r") as file:
        config = json.load(file)
else:
    with open(config_path, "w") as file:
        json.dump(DEFAULT_CONFIG, file, indent=4)
    config = DEFAULT_CONFIG
```

`json.load()` reads JSON into a Python dictionary; `json.dump()` writes one. `parents=True` creates missing parent folders, and `exist_ok=True` avoids an error if a folder already exists.

### Create a note

```python
content = input(":_")
file_name = input("File Name: ")

with open(f"Notes/Notes/{file_name}.md", "w") as file:
    file.write(content)
```

The `f` string inserts the filename. The `with` block closes the file automatically. Write mode (`"w"`) replaces a note if the same filename already exists. `input()` reads one line, so notes cannot be multi-line yet.

### Find and display a note

```python
file_name = input("File Name: ").strip().lower()

for item in notes_dir.iterdir():
    if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
        with open(item, "r", encoding="utf-8") as file:
            print(file.read())
        return
```

`iterdir()` checks each item in the notes folder. `stem` is the filename without `.md`; `name` includes it. Lowercasing makes matching case-insensitive, and `return` stops after the match.

### List notes

`file_tree()` loops through the notes folder and prints each filename and a formatted timestamp. `stat()` reads file metadata and `strftime()` formats the date. On Windows, `st_ctime` is the creation time; its meaning differs on some other operating systems.

### Run the command loop

```python
if __name__ == "__main__":
    username = set_up()
    
    running = True
    while running:
        command = input(f"{username}'s notes: ").strip().lower()

        if command == "create":
            create_file()
        elif command == "delete":
            delete_file()
        elif command == "edit":
            edit_file()
        elif command == "tree":
            file_tree()
        elif command == "view":
            view_file()
        elif command == "exit":
            print("Exiting")
            running = False

```

The loop dispatches commands to functions and ends when `running` becomes `False`. Commands must be typed exactly; unknown commands are ignored.
