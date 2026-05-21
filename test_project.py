from pathlib import Path
from project import group_files_by_extension, get_valid_directory, scan_files, organize_files
import pytest





def test_get_valid_directory(tmp_path):

    file = tmp_path / "test.txt"
    file.write_text("hello")

    validated = get_valid_directory(tmp_path)

    assert validated == tmp_path.resolve()


def test_get_valid_directory_empty_directory(tmp_path):

    with pytest.raises(ValueError):

        get_valid_directory(tmp_path)


def test_get_valid_directory_nonexistent_directory():

    with pytest.raises(ValueError):
        get_valid_directory(Path("does_not_exist"))

def test_scan_files(tmp_path):

    visible_file = tmp_path / "file.txt"
    hidden_file = tmp_path / ".hidden"

    visible_file.write_text("hello")
    hidden_file.write_text("hidden")

    files = scan_files(tmp_path)
    assert (visible_file in files)
    assert (hidden_file not in files)


def test_group_files_by_extension():

    files = [
        Path("photo.png"),
        Path("music.mp3"),
        Path("document.pdf"),
        Path("another_photo.png"),
        Path("README")
    ]

    assert group_files_by_extension(files) == {
        ".png": [
            Path("photo.png"),
            Path("another_photo.png")
        ],
        ".mp3": [
            Path("music.mp3")
        ],
        ".pdf": [
            Path("document.pdf")
        ],
        "no-extension": [
            Path("README")
        ]
    }

def test_organize_files(tmp_path):
    file = tmp_path / "photo.png"

    file.write_text("image")

    grouped = {
        "png": [file]
    }

    organize_files(tmp_path, grouped)

    moved_file = tmp_path / "png-files" / "photo.png"

    assert moved_file.exists()