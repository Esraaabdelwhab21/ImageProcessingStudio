
import numpy as np
from PIL import Image

from image_io import load_image
from convolution import convolve2d


def apply_sharpen(image):

    sharpen_kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ], dtype=np.float32)

    sharpened_image = convolve2d(image, sharpen_kernel)

    sharpened_image = np.clip(sharpened_image, 0, 255)

    return sharpened_image.astype(np.uint8)


if __name__ == "__main__":

    original_image = load_image("samples/test.jpg")

    sharpened_image = apply_sharpen(original_image)

    Image.fromarray(sharpened_image).save("samples/sharpen_test.jpg")

    print("Sharpen operation completed!")
    print("Original pixel:", original_image[100, 100])
    print("Sharpened pixel:", sharpened_image[100, 100])
    difference = np.abs(
        original_image.astype(np.int16) -
        sharpened_image.astype(np.int16)
    )

    print("Maximum difference:", np.max(difference))
    print("Changed pixels:", np.count_nonzero(difference))