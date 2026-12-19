# Automated File Organizer & Cleanup Utility

## Project Description
The Automated File Organizer is a Python-based utility that automatically organizes files into different folders based on their file extensions.

It helps users keep their folders clean and organized by moving files into appropriate categories.

## Features
- Automatically organizes files by extension.
- Creates category folders when needed.
- Supports Documents, Images, Videos, Archives, and Code files.
- Handles duplicate filenames by adding a number.
- Skips unsupported file types.
- Handles file permission and operating system errors.
- Displays an execution summary.

## Technologies Used
- Python
- os module
- shutil module
- pathlib module

## Project Structure
```text
File-Organizer/
│
├── organizer.py
└── README.md
```

## Supported File Types

| Category | Extensions |
|---|---|
| Documents | .pdf, .docx, .txt |
| Images | .jpg, .png, .jpeg |
| Videos | .mp4 |
| Archives | .zip, .rar |
| Code | .py, .java, .html, .css |

## How to Run

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Configure the target folder path in `organizer.py`.
5. Open the terminal.
6. Run the following command:

```bash
py organizer.py
```

## Sample Output

```text
===== FILE ORGANIZER =====

Moved: text.txt -> Documents

===== EXECUTION SUMMARY =====
Total files moved: 1
Files skipped: 1
Errors: 0

Organization completed!
```

## Learning Outcomes
- Understanding Python file handling.
- Working with directories and file paths.
- Using os and pathlib modules.
- Moving files using shutil.
- Handling exceptions with try-except.
- Implementing duplicate filename handling.

## Author
Govindu Gari Poojitha

B.Tech – Computer Science and Engineering
Mohan Babu University