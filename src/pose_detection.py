import cv2


def detect_pose(image_path):
    """
    Basic image preparation for the pose-detection stage.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    height, width = image.shape[:2]

    return {
        "image": image,
        "height": height,
        "width": width
    }