import json
from pathlib import Path
from datetime import datetime
import shutil
import os

DEFAULT_CONFIG = {"name": "user"}
notes_dir = Path("Notes")
config_dir = Path("Config")

width = shutil.get_terminal_size().columns
def set_up():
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

    return config["name"]


def create_file():
    print("Press Enter when finished to save File.")
    content = str(input(":_" ))
    file_name = str(input("File Name: "))

    with open(f"Notes/Notes/{file_name}.md", "w") as file:
        file.write(content)

    return


def edit_file():
    pass


def delete_file():
    file_name = str(input("File Name: "))

    for item in notes_dir.iterdir():
        if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
            try:
                os.remove(item)
            except FileNotFoundError:
                print("File does not exist.")


def view_file():
    file_name = input("File Name: ").strip().lower()
    
    for item in notes_dir.iterdir():
        
        if item.is_file() and file_name in (item.stem.lower(), item.name.lower()):
            
            with open(item, "r", encoding="utf-8") as file:
                print("\n" + f" {item.name} ".center(width, "="))
                print("\n" + file.read())
                print("\n" + f"=".center(width, "="))
            input("\nPress Enter to exit: ")
            return

    print("File not found.")




def file_tree():
    for item in notes_dir.iterdir():
        if item.is_file():
            print(f"name: {item.name}, Date: {datetime.fromtimestamp(item.stat().st_ctime).strftime('%Y-%m-%d %H:%M:%S')}")



if __name__ == "__main__":
    # Call set_up() once and store the username
    username = set_up()
    
    running = True
    while running:
        command = input(f"{username}'s notes: ")

        if command == "create":
            create_file()
        elif command == "tree":
            file_tree()
        elif command == "view":
            view_file()
        elif command == "exit":
            running = False