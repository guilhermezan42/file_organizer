from pathlib import Path
from project import group_files_by_extension, get_valid_directory

def test_group_files_by_extension():

    files = [
        Path("photo.png"),
        Path("music.mp3"),
        Path("document.pdf"),
        Path("another_photo.png"),
        Path("README")
    ]

    assert group_files_by_extension(files) == {
        "png": [
            Path("photo.png"),
            Path("another_photo.png")
        ],
        "mp3": [
            Path("music.mp3")
        ],
        "pdf": [
            Path("document.pdf")
        ],
        "no-extension": [
            Path("README")
        ]
    }