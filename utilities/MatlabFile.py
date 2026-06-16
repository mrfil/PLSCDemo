from typing import Any, Optional, Tuple

import h5py
import numpy as np
import scipy.io

from utilities.File import File


class MatlabFile(File):
    FILE_SUFFIX = "mat"

    @staticmethod
    def is_mat73(filename: str) -> bool:
        """returns True if file is a matlab v7.3 file"""
        try:
            with h5py.File(filename, "r") as _:
                return True

        except Exception:
            return False

    @classmethod
    def read(cls, source_filename: str, data_key: str, **kwargs) -> np.ndarray:
        """
        read matlab file (`.mat`) into np nd array
        NOTE: array returned will be in MATLAB column precedent representation.
            Use MatlabFile.mirror_diagonal() to rotate array
            into row-precedent (Python's default)
        """

        _source = cls.resolve_filename(filename=source_filename)
        cls.file_exists(_source)

        if cls.is_mat73(_source):
            return cls._read_mat73(_source, data_key)

        return cls._read_mat(_source, data_key)

    @classmethod
    def write(cls, write_data: Any, destination_filename: str, matrix_name: str, **kwargs) -> None:
        _destination = cls.resolve_filename(filename=destination_filename)

        scipy.io.savemat(_destination, {matrix_name: write_data}, **kwargs)

    @staticmethod
    def mirror_diagonal(input_arr: np.ndarray, target_shape: Optional[Tuple[int, int]] = None) -> np.ndarray:
        """
        swap between row and column order precedence (ie convert an array into equivalent structure
        matlab <=> python)
        """
        effective_shape = target_shape

        if effective_shape is None:
            effective_shape = input_arr.shape

        return input_arr.T.reshape(effective_shape[::-1]).T

    @classmethod
    def _read_mat73(cls, source_filename: str, data_key: str) -> np.ndarray:
        """for reading larger (> ~2gb) matlab arrays stored with -v7.3 flag"""
        with h5py.File(source_filename, "r") as f:
            return np.array(f[data_key])

    @classmethod
    def _read_mat(cls, source_filename: str, data_key: str) -> np.ndarray:
        mat_contents = scipy.io.loadmat(source_filename)

        return np.array(mat_contents[data_key])
