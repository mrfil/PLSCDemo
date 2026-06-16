import numpy as np
from PIL import Image

from utilities.File import File


class NPFile(File):
    FILE_SUFFIX = "npy"

    @classmethod
    def read(cls, source_filename: str, **kwargs) -> np.ndarray:
        _source = cls.resolve_filename(filename=source_filename)

        cls.file_exists(_source)

        return np.load(_source, **kwargs)

    @classmethod
    def write(cls, write_data: np.ndarray, destination_filename: str) -> None:
        _destination = cls.resolve_filename(filename=destination_filename)

        np.save(_destination, write_data)

    @classmethod
    def write_image(
        cls,
        write_data: np.ndarray,
        destination_filename: str,
        image_file_type: str = "png",
    ) -> None:
        image = Image.fromarray(write_data)

        effective_name = destination_filename

        if not destination_filename.endswith(image_file_type):
            effective_name = f"{destination_filename}.{image_file_type}"

        image.save(effective_name)

    @classmethod
    def read_image(cls, source_filename: str, **kwargs) -> np.ndarray:
        cls.file_exists(source_filename)

        return np.array(Image.open(source_filename))
