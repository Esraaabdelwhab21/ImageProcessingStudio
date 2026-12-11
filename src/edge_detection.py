import numpy as np
from PIL import Image

from image_io import load_image
from convolution import convolve2d
from point_operations import convert_to_grayscale

def apply_edge_detection(image):

    gray_image = convert_to_grayscale(image)

    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=np.float32)

    sobel_y = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ], dtype=np.float32)
    gx = convolve2d(gray_image, sobel_x)
    gy = convolve2d(gray_image, sobel_y)

    edge_magnitude = np.sqrt(gx**2 + gy**2)

    edge_image = np.clip(edge_magnitude, 0, 255)
    return edge_image.astype(np.uint8)


if __name__ == "__main__":

    original_image = load_image("samples/test.jpg")

    edge_image = apply_edge_detection(original_image)

    Image.fromarray(edge_image).save("samples/edge_test.jpg")

    print("Edge Detection completed!")
    print("Original image shape:", original_image.shape)
    print("Edge image shape:", edge_image.shape)
    print("Maximum edge intensity:", np.max(edge_image))
    print("Detected edge pixels:", np.count_nonzero(edge_image))