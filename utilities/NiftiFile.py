import nibabel as nib
import numpy as np

from utilities.File import File


class NiftiFile(File):
    FILE_SUFFIX = ["nii", "nii.gz"]

    @classmethod
    def read(cls, source_filename: str) -> np.ndarray:
        _source = cls.resolve_filename(filename=source_filename)

        cls.file_exists(_source)

        return nib.load(_source).get_fdata()

    @classmethod
    def write(cls, write_data: np.ndarray, destination_filename: str, **kwargs) -> None:
        _destination = cls.resolve_filename(filename=destination_filename)

        nifti_img = nib.Nifti1Image(write_data, affine=np.eye(4), **kwargs)  # Identity affine matrix by default

        nib.save(nifti_img, _destination)
