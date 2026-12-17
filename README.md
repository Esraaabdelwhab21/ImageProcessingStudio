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
├── dist/
│   └── ImageProcessingStudio.exe
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### Using Python
1. Install Python.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Run the application from the project root:

```bash
python src/gui.py
```

### Using the Executable
Run `ImageProcessingStudio.exe` from the `dist` folder.

## Team Members and Contributions

| Team Member | Responsibility |

| Malak | Point Operations |

| Esraa | Convolution |

| Eman | Blur |

| Alaa | Sharpen |

| Wesam | Edge Detection |

| Nada | GUI |
