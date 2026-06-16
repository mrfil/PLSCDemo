import re
from dataclasses import dataclass

import numpy as np

from utilities.JSONFile import JSONFile


@dataclass
class BoundingBox:
    x1: int
    x2: int
    y1: int
    y2: int

    HASH_FORMAT_REGEX = r"^\d+_\d+_\d+_\d+$"

    def __post_init__(self):
        if self.x2 <= self.x1:
            raise ValueError("x2 must be larger than x1")

        if self.y2 <= self.y1:
            raise ValueError("y2 must be larger than y1")

    def __str__(self):
        return f"BoundingBox: ({self.x1},{self.y1}), ({self.x2}, {self.y2}), width={self.width}, height={self.height}"

    def save_as_json(self, destination_filename: str) -> None:
        JSONFile.write(
            {"x1": self.x1, "x2": self.x2, "y1": self.y1, "y2": self.y2},
            destination_filename=destination_filename,
        )

    def subset_arr(self, input_arr: np.ndarray, swap_axes: bool = False) -> np.ndarray:
        """input_arr[roi.x1 - 1 : roi.x2, roi.y1 - 1 : roi.y2, :, :]"""
        if len(input_arr.shape) == 2:
            if swap_axes:
                return input_arr[self.y1 - 1 : self.y2, self.x1 - 1 : self.x2]

            return input_arr[self.x1 - 1 : self.x2, self.y1 - 1 : self.y2]

        if len(input_arr.shape) == 4:
            if swap_axes:
                input_arr[self.y1 - 1 : self.y2, self.x1 - 1 : self.x2, :, :]

            return input_arr[self.x1 - 1 : self.x2, self.y1 - 1 : self.y2, :, :]

        raise Exception("Error! can't subset array not of 2 or 4 dimensions")

    @classmethod
    def from_json(cls, json_path: str) -> "BoundingBox":
        """alternative init method to create from string pointing to serialized BoundingBox"""
        data = JSONFile.read(json_path)

        return cls(x1=data["x1"], x2=data["x2"], y1=data["y1"], y2=data["y2"])

    @classmethod
    def _is_valid_roi_hash(cls, potential_hash: str) -> bool:
        return bool(re.match(cls.HASH_FORMAT_REGEX, potential_hash))

    @classmethod
    def from_hash(cls, roi_hash: str) -> "BoundingBox":
        if not cls._is_valid_roi_hash(roi_hash):
            raise Exception(f"Error, provided roi hash is not valid: {roi_hash}")

        x1, x2, y1, y2 = roi_hash.split("_")

        return cls(x1=int(x1), x2=int(x2), y1=int(y1), y2=int(y2))

    @property
    def height(self) -> int:
        return self.y2 - self.y1

    @property
    def width(self) -> int:
        return self.x2 - self.x1

    @property
    def hash(self) -> str:
        return f"{self.x1}_{self.x2}_{self.y1}_{self.y2}"
