
import numpy as np
from PIL import Image

from image_io import load_image
from convolution import convolve2d


def apply_mean_blur(image):

    blur_kernel = np.array([
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ], dtype=np.float32) / 9

    blurred_image = convolve2d(image, blur_kernel)

    blurred_image = np.clip(blurred_image, 0, 255)

    return blurred_image.astype(np.uint8)


if __name__ == "__main__":

    original_image = load_image("samples/test.jpg")

    blurred_image = apply_mean_blur(original_image)

    Image.fromarray(blurred_image).save("samples/blur_test.jpg")

    print("Blur operation completed!")
    print("Original pixel:", original_image[100, 100])
    print("Blurred pixel:", blurred_image[100, 100])
    difference = np.abs(
        original_image.astype(np.int16) -
        blurred_image.astype(np.int16)
    )

    print("Maximum difference:", np.max(difference))
    print("Changed pixels:", np.count_nonzero(difference))