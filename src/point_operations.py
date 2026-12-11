
import numpy as np
from PIL import Image
from image_io import load_image


def adjust_brightness(image, value):
    """
    Increase or decrease image brightness.
    value: positive number makes image brighter.
           negative number makes image darker.
    """

    adjusted_image = image.astype(np.int16) + value

    adjusted_image = np.clip(adjusted_image, 0, 255)

    return adjusted_image.astype(np.uint8)

def negative_image(image):
    negative = 255 - image.astype(np.int16)
    return negative.astype(np.uint8)

def convert_to_grayscale(image):
    grayscale = (
        0.299 * image[:, :, 0] +
        0.587 * image[:, :, 1] +
        0.114 * image[:, :, 2]
    )

    return grayscale.astype(np.uint8)


def adjust_contrast(image, factor):
    contrast = 127.5 + factor * (image.astype(np.float32) - 127.5)

    contrast = np.clip(contrast, 0, 255)

    return contrast.astype(np.uint8)



if __name__ == "__main__":

    original_image = load_image("samples/test.jpg")

    bright_image = adjust_brightness(original_image, 40)

    Image.fromarray(bright_image).save("samples/bright_test.jpg")

    print("Brightness adjustment completed!")
    print("Original pixel:", original_image[0, 0])
    print("New pixel:", bright_image[0, 0])
    negative = negative_image(original_image)

    Image.fromarray(negative).save("samples/negative_test.jpg")

    print("Negative operation completed!")
    print("Original pixel:", original_image[0, 0])
    print("Negative pixel:", negative[0, 0])

    grayscale = convert_to_grayscale(original_image)

    Image.fromarray(grayscale).save("samples/grayscale_test.jpg")

    print("Grayscale operation completed!")
    print("Grayscale pixel:", grayscale[0, 0])

    contrast_image = adjust_contrast(original_image, 1.5)

    Image.fromarray(contrast_image).save("samples/contrast_test.jpg")

    print("Contrast adjustment completed!")
    print("Contrast pixel:", contrast_image[0, 0])