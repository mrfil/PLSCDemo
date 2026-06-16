import json
from typing import Any

from utilities.File import File


class JSONFile(File):
    FILE_SUFFIX = "json"

    @classmethod
    def read(cls, source_filename: str, **kwargs) -> Any:
        """
        Read JSON file into a Python object.
        """
        _source = cls.resolve_filename(filename=source_filename)
        cls.file_exists(_source)

        with open(_source, "r", encoding=kwargs.get("encoding", "utf-8")) as f:
            return json.load(f)

    @classmethod
    def write(cls, write_data: Any, destination_filename: str, **kwargs) -> None:
        """
        Write Python object to JSON file.
        """
        _destination = cls.resolve_filename(filename=destination_filename)

        with open(_destination, "w", encoding=kwargs.get("encoding", "utf-8")) as f:
            json.dump(write_data, f, ensure_ascii=kwargs.get("ensure_ascii", False), indent=kwargs.get("indent", 4))
