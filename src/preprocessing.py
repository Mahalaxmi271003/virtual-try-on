from PIL import Image
import numpy as np


def load_image(image_path):
    """
    Load an image and convert it to RGB format.
    """
    image = Image.open(image_path).convert("RGB")
    return image


def resize_image(image, size=(512, 512)):
    """
    Resize an image to the required model input size.
    """
    return image.resize(size)


def image_to_array(image):
    """
    Convert PIL image into a NumPy array.
    """
    return np.array(image)


def preprocess_image(image_path, size=(512, 512)):
    """
    Complete preprocessing pipeline for an input image.
    """
    image = load_image(image_path)
    image = resize_image(image, size)
    image_array = image_to_array(image)

    return image, image_array