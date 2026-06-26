"""Tests for fileutils module."""

import json

import pytest

from src.fileutils.paths import change_extension, ensure_directory, get_extension
from src.fileutils.readers import read_csv_as_dicts, read_json, read_lines
from src.fileutils.writers import write_json, write_lines


class TestReadLines:
    def test_read_stripped(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("  hello  \n  world  \n")
        assert read_lines(str(f)) == ["hello", "world"]

    def test_read_not_stripped(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("  hello  \n  world  \n")
        assert read_lines(str(f), strip=False) == ["  hello  ", "  world  "]

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_lines("/nonexistent/file.txt")


class TestReadJson:
    def test_read_dict(self, tmp_path):
        f = tmp_path / "test.json"
        f.write_text('{"key": "value"}')
        assert read_json(str(f)) == {"key": "value"}

    def test_read_list(self, tmp_path):
        f = tmp_path / "test.json"
        f.write_text("[1, 2, 3]")
        assert read_json(str(f)) == [1, 2, 3]

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/file.json")

    def test_invalid_json(self, tmp_path):
        f = tmp_path / "test.json"
        f.write_text("not valid json")
        with pytest.raises(json.JSONDecodeError):
            read_json(str(f))


class TestReadCsvAsDicts:
    def test_simple_csv(self, tmp_path):
        f = tmp_path / "test.csv"
        f.write_text("name,age\nAlice,30\nBob,25\n")
        result = read_csv_as_dicts(str(f))
        assert result == [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_csv_as_dicts("/nonexistent/file.csv")


class TestWriteLines:
    def test_write_lines(self, tmp_path):
        f = tmp_path / "output.txt"
        write_lines(str(f), ["hello", "world"])
        assert f.read_text() == "hello\nworld\n"

    def test_creates_parent_dirs(self, tmp_path):
        f = tmp_path / "sub" / "dir" / "output.txt"
        write_lines(str(f), ["test"])
        assert f.read_text() == "test\n"


class TestWriteJson:
    def test_write_dict(self, tmp_path):
        f = tmp_path / "output.json"
        write_json(str(f), {"key": "value"})
        data = json.loads(f.read_text())
        assert data == {"key": "value"}

    def test_write_list(self, tmp_path):
        f = tmp_path / "output.json"
        write_json(str(f), [1, 2, 3])
        data = json.loads(f.read_text())
        assert data == [1, 2, 3]

    def test_creates_parent_dirs(self, tmp_path):
        f = tmp_path / "sub" / "output.json"
        write_json(str(f), {"a": 1})
        assert f.exists()


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_path):
        new_dir = tmp_path / "new" / "nested" / "dir"
        result = ensure_directory(str(new_dir))
        assert new_dir.exists()
        assert new_dir.is_dir()
        assert result == new_dir

    def test_existing_directory(self, tmp_path):
        result = ensure_directory(str(tmp_path))
        assert result == tmp_path


class TestGetExtension:
    def test_normal_extension(self):
        assert get_extension("file.txt") == "txt"

    def test_multiple_dots(self):
        assert get_extension("archive.tar.gz") == "gz"

    def test_no_extension(self):
        assert get_extension("Makefile") == ""

    def test_hidden_file(self):
        assert get_extension(".gitignore") == ""


class TestChangeExtension:
    def test_change_extension(self):
        assert change_extension("file.txt", "md") == "file.md"

    def test_change_nested_path(self):
        result = change_extension("/path/to/file.py", "js")
        assert result == "/path/to/file.js"
