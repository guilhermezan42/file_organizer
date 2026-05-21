# File Organizer

### Video Demo:

https://youtu.be/df80tgRSua0

### How to Use:

python project.py directory-path

ex: python project.py ~/Downloads

#### Description:

File Organizer is a CLI tool written in Python that automatically organizes files inside a directory based on their file extensions.

The program scans a target directory, groups files by extension, creates categorized folders, and moves the files into their corresponding folders.

For example:

- .png files → png-files/
- .pdf files → pdf-files/
- files without extensions → no-extension-files/

## Features

- Organizes files automatically by extension
- Creates folders dynamically based on file type
- Ignores hidden files
- Prevents organizing dangerous directories such as the home and root directories
- Generates a report showing all moved files
- Uses command-line arguments with argparse
- Includes automated tests with pytest

---

## Project Structure

The project contains the following files:

- `project.py`
  - Main application logic.
  - Contains all functions responsible for validating directories, scanning files, grouping files by extension, and organizing them.

- `test_project.py`
  - Contains automated tests written with pytest.
  - Tests include directory validation, grouping logic, hidden file handling, and filesystem operations.

- `requirements.txt`
  - Lists external dependencies required for the project.

---

## Testing

The project includes automated tests using `pytest`.

The tests cover:

- Valid directory validation
- Empty directory handling
- Nonexistent directory handling
- Hidden file filtering
- File grouping by extension
- File organization and movement

The tests use pytest's `tmp_path` to safely create temporary directories and files without affecting the real filesystem.

## Challenges and Lessons Learned

One of the biggest challenges during development was working with filesystem manipulation safely.

I had to carefully handle edge cases such as nonexistent directories, empty directories, hidden files, and invalid paths.

Another challenge was designing the project in a modular way instead of writing a single large procedural script. Separating responsibilities into small functions made the project cleaner and significantly easier to test.

This project helped me improve my understanding of:

- pathlib
- argparse
- filesystem manipulation
- testing with pytest
- modularization

---

## Design Choices

An important design choice was separating the application into multiple small functions instead of writing everything inside `main()`. This makes the code more modular, easier to test, and easier to extend in the future.

The project follows a pipeline structure:

1. Parse and validate arguments
2. Validate the target directory
3. Scan files
4. Group files by extension
5. Create destination folders
6. Move files
7. Generate a final report

## Edge Cases

I decided to ignore hidden files because these files are often system-related files that should not be moved automatically.

Additionally, the program refuses to organize the home directory and the root directory as a safety measure to avoid accidentally moving important system or user files.

## Future Improvements

Some possible future improvements include:

- Recursive organization of nested directories
- Duplicate filename handling
- Logging system
- Undo functionality
- Custom configuration files
- Organization by file type categories instead of only extensions
