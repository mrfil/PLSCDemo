import os
from abc import ABC, abstractmethod
from typing import Any, List, Union


class File(ABC):
    """
    Extend with a concrete subclass for each file type
    """

    FILE_SUFFIX: Union[str, List[str]] = None

    @classmethod
    def is_type(cls, file_path: str) -> bool:
        if cls.FILE_SUFFIX is None:
            raise Exception("Inheriting class missing FILE_SUFFIX cls variable")

        suffixes = cls.FILE_SUFFIX if isinstance(cls.FILE_SUFFIX, list) else [cls.FILE_SUFFIX]
        normalized_suffixes = [s if s.startswith(".") else f".{s}" for s in suffixes]

        file_suffix = cls.get_file_suffix(file_path).lower()
        return file_suffix in [s.lower() for s in normalized_suffixes]

    @classmethod
    def resolve_filename(cls, filename: str) -> str:
        """returns filename guaranteed to have correct file type"""

        if not filename:
            raise ValueError("Filename cannot be empty or None.")

        if cls.FILE_SUFFIX is None:
            raise Exception("Inheriting class missing FILE_SUFFIX cls variable")

        suffixes = cls.FILE_SUFFIX if isinstance(cls.FILE_SUFFIX, list) else [cls.FILE_SUFFIX]

        for suffix in suffixes:
            if filename.lower().endswith(suffix.lower()):
                return filename

        base, _ = os.path.splitext(filename)

        return f"{base}.{suffixes[0]}"

    @staticmethod
    def file_exists(source_filename: str) -> bool:
        if not os.path.exists(source_filename):
            raise FileNotFoundError(f"File '{source_filename}' not found.")

        return True

    @staticmethod
    def get_file_suffix(file_path: str) -> str:
        return os.path.splitext(file_path)[1]

    @classmethod
    @abstractmethod
    def read(cls, source_filename: str, **kwargs) -> Any:
        raise NotImplementedError("Subclasses must implement `read`")

    @classmethod
    @abstractmethod
    def write(cls, write_data: Any, destination_filename: str, **kwargs) -> None:
        raise NotImplementedError("Subclasses must implement `write`")
