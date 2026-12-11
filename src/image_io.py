
from PIL import Image
import numpy as np

def load_image(path):
    image = Image.open(path).convert("RGB")
    return np.array(image)


if __name__ == "__main__":
    image = load_image("samples/test.jpg")

    print("Image loaded successfully!")
    print("Image shape:", image.shape)
    print("Data type:", image.dtype)
    print("First pixel:", image[0, 0])
