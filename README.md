# Image Processing Studio

## Project Overview
Image Processing Studio is a Python application that allows users to load digital images, apply different image processing operations, compare the original and processed images, and save the results.

## Features

### Point Operations
- Brightness Adjustment
- Negative Image
- Grayscale Conversion
- Contrast Adjustment

### Spatial Filtering
- Mean Blur
- Image Sharpening
- Edge Detection using Sobel Operators

### Graphical User Interface
- Load images from the computer.
- Display original and processed images side by side.
- Apply image processing operations using buttons.
- Save processed images.

## Technologies Used
- Python 3
- NumPy
- Pillow (PIL)
- Tkinter

## Project Structure

```text
ImageProcessingStudio/
├── samples/
├── src/
│   ├── image_io.py
│   ├── point_operations.py
│   ├── convolution.py
│   ├── blur.py
│   ├── sharpen.py
│   ├── edge_detection.py
│   └── gui.py
└── README.md
```

## How to Run

1. Open the project folder in VS Code.
2. Activate the virtual environment.
3. Run the following command from the project root:

```bash
python src/gui.py
```

## Team Members
To be completed with the team members' names and contributions.