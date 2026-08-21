from PIL import Image


def align_garment(garment_path, target_size=(512, 512)):
    """
    Prepare the garment image for the virtual try-on model.
    """

    garment = Image.open(garment_path).convert("RGB")

    garment = garment.resize(target_size)

    return garment