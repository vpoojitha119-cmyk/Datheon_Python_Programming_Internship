
import os
import shutil
from pathlib import Path

# Select a test folder on Desktop
folder_path = Path.home() / "OneDrive" / "Desktop" / "Organizer_Test"
# Extension mapping
file_types = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".mp4": "Videos",
    ".zip": "Archives",
    ".rar": "Archives",
    ".py": "Code",
    ".java": "Code",
    ".html": "Code",
    ".css": "Code"
}

total_moved = 0
skipped = 0
errors = 0

print("===== FILE ORGANIZER =====")

if not folder_path.exists():
    print("Folder does not exist!")

else:
    with os.scandir(folder_path) as files:

        for entry in files:

            if not entry.is_file():
                continue

            file = Path(entry.path)
            extension = file.suffix.lower()

            category = file_types.get(extension)

            if category is None:
                skipped += 1
                continue

            destination_folder = folder_path / category
            destination_folder.mkdir(exist_ok=True)

            destination = destination_folder / file.name

            counter = 1

            while destination.exists():
                destination = destination_folder / (
                    f"{file.stem}_{counter}{file.suffix}"
                )
                counter += 1

            try:
                shutil.move(str(file), str(destination))
                print(f"Moved: {file.name} -> {category}")
                total_moved += 1
                
            except FileExistsError:
                print("File already exists:", file.name)
                errors += 1

            except PermissionError:
                print("Permission denied:", file.name)
                errors += 1
            

            except OSError as e:
                print("Error:", e)
                errors += 1

    print("\n===== EXECUTION SUMMARY =====")
    print("Total files moved:", total_moved)
    print("Files skipped:", skipped)
    print("Errors:", errors)
    print("Organization completed!")
    