import sys
from pathlib import Path


def main():
    # Prompt the user for a folder path
    folder_str = input("Enter Path of Folder: ")

    # Strip whitespace and any leading/trailing quote characters.
    # This handles cases where the user pastes a path copied with
    # quotes included (e.g. Windows "Copy as path", or drag-and-drop
    # on some Mac terminals).
    folder_str = folder_str.strip().strip('"').strip("'")

    # Convert the string to a Path object.
    # - expanduser() resolves "~" to the user's home directory (Mac/Linux)
    # - resolve() converts relative paths to absolute paths and
    #   normalizes slashes for whichever OS this runs on
    input_folder = Path(folder_str).expanduser().resolve()

    # Make sure the path actually exists before trying to read it
    if not input_folder.exists():
        print(f"Error: '{input_folder}' does not exist.")
        sys.exit(1)

    # Make sure the path points to a folder, not a file
    if not input_folder.is_dir():
        print(f"Error: '{input_folder}' is not a folder.")
        sys.exit(1)

    # Get everything inside the folder (files and subfolders)
    contents = list(input_folder.iterdir())

    # Handle the case where the folder has nothing in it
    if not contents:
        print("Folder is empty.")
        return

    # Print each item, labeling it as a directory or a file
    print(f"\nContents of {input_folder}:\n")
    for item in contents:
        kind = "DIR " if item.is_dir() else "FILE"
        print(f"[{kind}] {item.name}")


if __name__ == "__main__":
    # Only run main() if this script is executed directly
    # (not if it's imported as a module elsewhere)
    main()