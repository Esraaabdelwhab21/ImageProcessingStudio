
import numpy as np


def convolve2d(image, kernel):

    image = image.astype(np.float32)
    kernel = np.array(kernel, dtype=np.float32)

    kernel_height, kernel_width = kernel.shape

    pad_h = kernel_height // 2
    pad_w = kernel_width // 2

    if image.ndim == 2:
        padded = np.pad(
            image,
            ((pad_h, pad_h), (pad_w, pad_w)),
            mode="reflect"
        )

        output = np.zeros(image.shape, dtype=np.float32)

        flipped_kernel = np.flip(kernel)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):

                region = padded[
                    i:i + kernel_height,
                    j:j + kernel_width
                ]

                output[i, j] = np.sum(
                    region * flipped_kernel
                )

        return output

    elif image.ndim == 3:
        output = np.zeros(image.shape, dtype=np.float32)

        for channel in range(image.shape[2]):
            output[:, :, channel] = convolve2d(
                image[:, :, channel],
                kernel
            )

        return output

    else:
        raise ValueError("Unsupported image dimensions")



if __name__ == "__main__":

    test_image = np.array([
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ], dtype=np.uint8)

    identity_kernel = np.array([
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ])

    result = convolve2d(test_image, identity_kernel)

    print("Original Image:")
    print(test_image)

    print("\nConvolution Result:")
    print(result)
