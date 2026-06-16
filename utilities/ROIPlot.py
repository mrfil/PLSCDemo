from typing import Optional

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

from utilities.BoundingBox import BoundingBox


class ROIPlot:
    def __init__(self, image_arr: np.ndarray, roi: Optional[BoundingBox] = None) -> None:
        """
        Initializes the ROIPlot with an image and an optional ROI.

        Args:
            image_arr (np.array): The image array to be visualized.
            roi (Optional[BoundingBox]): Optional bounding box to draw.
            If None, a box around the entire image will be drawn.
        """
        self.image_arr = image_arr
        self.roi = roi

    def _draw_bbox(self) -> None:
        """
        Draws a bounding box on the image based on the provided ROI.
        """
        plt.figure(figsize=(8, 6), facecolor="grey")
        plt.imshow(self.image_arr, cmap="gray")

        if self.roi:
            bbox = patches.Rectangle(
                (self.roi.x1, self.roi.y1), self.roi.width, self.roi.height, edgecolor="r", linewidth=1, fill=False
            )
            plt.gca().add_patch(bbox)
            plt.text(self.roi.x1, self.roi.y1 - 5, f"({self.roi.x1}, {self.roi.y1})", color="r", fontsize=10)
            plt.text(self.roi.x2 - 30, self.roi.y2 + 10, f"({self.roi.x2}, {self.roi.y2})", color="r", fontsize=10)

        else:
            height, width = self.image_arr.shape
            bbox = patches.Rectangle((0, 0), width - 1, height - 1, edgecolor="r", linewidth=1, fill=False)

            plt.gca().add_patch(bbox)

    def show(self) -> None:
        """
        Displays the image with the ROI overlay in a notebook.
        """
        self._draw_bbox()

        plt.show()

    def write_plot(self, save_file_location: str, *args, **kwargs) -> None:
        """
        Saves the image with the ROI overlay to the specified file path.

        Args:
            save_file_location (str): The file path where the image will be saved.
        """
        self._draw_bbox()
        plt.savefig(save_file_location, *args, **kwargs)

        plt.close()

    def show_subplot(self):
        plt.figure(figsize=(4, 3), facecolor="grey")

        dyn_subvolume = (
            self.image_arr[self.roi.y1 - 1 : self.roi.y2, self.roi.x1 - 1 : self.roi.x2]
            if self.roi is not None
            else self.image_arr
        )

        plt.imshow(dyn_subvolume, cmap="gray")

        plt.show()
