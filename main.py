import json
from pathlib import Path
from datetime import datetime
import shutil

BASE_DIR = Path(__file__).resolve().parent
notes_dir = BASE_DIR / "Notes"
config_dir = BASE_DIR / "Config"

DEFAULT_CONFIG = {"name": "user"}
width = shutil.get_terminal_size().columns


def set_up():
    notes_dir.mkdir(parents=True, exist_ok=True)
    config_dir.mkdir(parents=True, exist_ok=True)

    config_path = config_dir / "config.json"

    if config_path.is_file():
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)
    else:
        with open(config_path, "w", encoding="utf-8") as file:
            json.dump(DEFAULT_CONFIG, file, indent=4)
        config = DEFAULT_CONFIG

    print("\n" + f" {config["name"]}'s daily Note Entries ".center(width, "=") + "\n")
    return config["name"]


def create_file():
    print("Press Enter when finished to save File.")
    content = input(":_ ")
    file_name = input("File Name: ").strip()

    file_path = notes_dir / f"{Path(file_name).stem}.md"
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"Saved {file_path.name}")


def edit_file():
    file_name = input("File Name: ").strip().lower()

    for item in notes_dir.iterdir():
        if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
            with open(item, "r", encoding="utf-8") as file:
                current_content = file.read()

            new_content = input(f"Current content:\n{current_content}\n\nNew content: ")

            with open(item, "w", encoding="utf-8") as file:
                file.write(new_content)

            print("File updated!")
            return

    print("File not found.")


def delete_file():
    file_name = input("File Name: ").strip().lower()

    for item in notes_dir.iterdir():
        if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
            item.unlink(missing_ok=True)
            print(f"Deleted {item.name}")
            return

    print("File not found.")


def view_file():
    file_name = input("File Name: ").strip().lower()
    
    for item in notes_dir.iterdir():
        if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
            with open(item, "r", encoding="utf-8") as file:
                print("\n" + f" {item.name} ".center(width, "="))
                print("\n" + file.read())
                print("\n" + "=".center(width, "="))
            input("\nPress Enter to exit: ")
            return

    print("File not found.")


def file_tree():
    for item in notes_dir.iterdir():
        if item.is_file():
            date_str = datetime.fromtimestamp(item.stat().st_ctime).strftime('%Y-%m-%d %H:%M:%S')
            print(f"name: {item.name}, Date: {date_str}")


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

