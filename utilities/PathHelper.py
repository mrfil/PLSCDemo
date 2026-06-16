import os


class PathHelper:
    @classmethod
    def resolve_file_name(cls, path: str) -> str:
        """returns filename for a given file path"""
        parts = os.path.splitext(os.path.basename(path))

        if not parts:
            raise Exception("Error! no path parts available")

        return parts[0]

    @staticmethod
    def _ensure_directory_exists(directory: str) -> None:
        if not os.path.exists(directory):
            os.makedirs(directory)

    @classmethod
    def resolve_directory(
        cls,
        *path_elements: str,
        prepend_cwd: bool = True,
        create_if_not_exists: bool = True,
    ) -> str:
        """returns fully qualified directory path for given elements"""
        effective_path_elements = list(path_elements)

        # Prepend the current working directory if requested
        if prepend_cwd:
            effective_path_elements = [os.getcwd()] + effective_path_elements

        full_path = os.path.join(*effective_path_elements)

        # Optionally create the dir if it does not exist
        if create_if_not_exists:
            cls._ensure_directory_exists(full_path)

        return full_path

    @classmethod
    def resolve_file_path(cls, *path_elements: str, prepend_cwd: bool = True) -> str:
        """returns fully qualified file path for given elements"""
        effective_path_elements = list(path_elements)

        # Prepend the current working directory if requested
        if prepend_cwd:
            effective_path_elements = [os.getcwd()] + effective_path_elements

        return os.path.join(*effective_path_elements)
