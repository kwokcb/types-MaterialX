import MaterialX.PyMaterialXRender as mx_render
from _typeshed import Incomplete

logger: Incomplete
have_matplot: bool

class OiioImageLoader(mx_render.ImageLoader):
    """
    A MaterialX ImageLoader implementation that uses OpenImageIO to read image files.
    
    Inherits from MaterialX.ImageLoader and implements the required interface methods.
    Supports common image formats like PNG, JPEG, TIFF, EXR, HDR, etc.
    """
    preview: bool
    identifier: str
    color_space: Incomplete
    def __init__(self) -> None:
        """
        Initialize the OiioImageLoader and set supported extensions."""
    def supportedExtensions(self):
        """
        Derived method to return a set of supported image file extensions.
        """
    def set_preview(self, value) -> None:
        """
        Set whether to preview images when loading and saving

        @param value: Boolean indicating whether to enable preview
        """
    def get_identifier(self): ...
    def previewImage(self, title, data, width, height, nchannels, color_space) -> None:
        """
        Utility method to preview an image using matplotlib.
        Handles normalization and dtype for correct display.

        @param title: Title for the preview window
        @param data: Image data array
        @param width: Image width
        @param height: Image height
        @param nchannels: Number of image channels
        @param color_space: Color space of the image
        """
    def loadImage(self, filePath):
        """
        Load an image from the file system (MaterialX interface method).

        @param filePath (MaterialX.FilePath): Path to the image file
        @returns MaterialX.ImagePtr: MaterialX Image object or None if loading fails
        """
    def saveImage(self, filePath, image, verticalFlip: bool = False):
        """
        @brief Saves an image to disk using OpenImageIO (OIIO).

        @param filePath The file path where the image will be saved. Expected to have an asString() method.
        @param image The MaterialX image object to save.
        @param verticalFlip Whether to vertically flip the image before saving. (Currently unused.)
        @return True if the image was saved successfully, False otherwise.
        """

def test_load_save() -> None:
    """
    Example usage of the OiioImageLoader class with MaterialX ImageHandler.
    """
