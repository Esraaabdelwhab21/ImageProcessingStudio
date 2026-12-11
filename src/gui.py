
import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import Image, ImageTk
import numpy as np


from point_operations import (
    adjust_brightness,
    negative_image,
    convert_to_grayscale,
    adjust_contrast
)

from blur import apply_mean_blur
from sharpen import apply_sharpen
from edge_detection import apply_edge_detection


# Store images
original_image = None
processed_image = None

original_photo = None
processed_photo = None


# Load image function
def load_image_file():
    global original_image, processed_image

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png *.bmp")
        ]
    )

    if not file_path:
        return

    try:
        original_image = np.array(
            Image.open(file_path).convert("RGB")
        )

        processed_image = None

        display_image(original_image, original_label, "original")

        processed_label.config(
            image="",
            text="No Image Processed"
        )

    except Exception as error:
        messagebox.showerror("Error", str(error))


# Display image function
def display_image(image_array, label, image_type):
    global original_photo, processed_photo

    image = Image.fromarray(image_array)
    image.thumbnail((450, 450))

    photo = ImageTk.PhotoImage(image)

    label.config(image=photo, text="")

    if image_type == "original":
        original_photo = photo
    else:
        processed_photo = photo


def process_image(operation):

    global processed_image

    if original_image is None:
        messagebox.showwarning(
            "Warning",
            "Please load an image first!"
        )
        return

    if operation == "Negative":
        processed_image = negative_image(original_image)

    elif operation == "Grayscale":
        processed_image = convert_to_grayscale(original_image)

    elif operation == "Brightness":
        processed_image = adjust_brightness(original_image, 40)

    elif operation == "Contrast":
        processed_image = adjust_contrast(original_image, 1.5)

    elif operation == "Blur":
        processed_image = apply_mean_blur(original_image)

    elif operation == "Sharpen":
        processed_image = apply_sharpen(original_image)

    elif operation == "Edge Detection":
        processed_image = apply_edge_detection(original_image)

    display_image(processed_image, processed_label, "processed")

def save_processed_image():

    if processed_image is None:
        messagebox.showwarning(
            "Warning",
            "No processed image to save!"
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG Image", "*.png"),
            ("JPEG Image", "*.jpg")
        ]
    )

    if not file_path:
        return

    Image.fromarray(processed_image).save(file_path)

    messagebox.showinfo(
        "Success",
        "Image saved successfully!"
    )





# Create main window
root = tk.Tk()

root.title("Image Processing Studio")
root.geometry("1200x750")
root.configure(bg="#20232A")


# Main title
title = tk.Label(
    root,
    text="Image Processing Studio",
    font=("Arial", 24, "bold"),
    bg="#20232A",
    fg="white"
)
title.pack(pady=20)


# Images display area
images_frame = tk.Frame(root, bg="#20232A")
images_frame.pack(pady=20, fill="both", expand=True)


# Original image section
original_frame = tk.Frame(images_frame, bg="#30343B")
original_frame.pack(
    side="left",
    padx=30,
    fill="both",
    expand=True
)

original_title = tk.Label(
    original_frame,
    text="Original Image",
    font=("Arial", 16, "bold"),
    bg="#30343B",
    fg="white"
)
original_title.pack(pady=10)

original_label = tk.Label(
    original_frame,
    text="No Image Loaded",
    bg="#30343B",
    fg="white"
)
original_label.pack(pady=10)


# Processed image section
processed_frame = tk.Frame(images_frame, bg="#30343B")
processed_frame.pack(
    side="right",
    padx=30,
    fill="both",
    expand=True
)

processed_title = tk.Label(
    processed_frame,
    text="Processed Image",
    font=("Arial", 16, "bold"),
    bg="#30343B",
    fg="white"
)
processed_title.pack(pady=10)

processed_label = tk.Label(
    processed_frame,
    text="No Image Processed",
    bg="#30343B",
    fg="white"
)
processed_label.pack(pady=10)


# Load Image Button
load_button = tk.Button(
    root,
    text="Load Image",
    font=("Arial", 12, "bold"),
    bg="#007ACC",
    fg="white",
    padx=20,
    pady=10,
    command=load_image_file
)
load_button.pack(pady=10)


# Run application

# Processing Buttons
buttons_frame = tk.Frame(root, bg="#20232A")
buttons_frame.pack(pady=15)

operations = [
    "Negative",
    "Grayscale",
    "Brightness",
    "Contrast",
    "Blur",
    "Sharpen",
    "Edge Detection"
]

for operation in operations:

    button = tk.Button(
        buttons_frame,
        text=operation,
        font=("Arial", 10, "bold"),
        bg="#007ACC",
        fg="white",
        padx=12,
        pady=8,
        command=lambda op=operation: process_image(op)
    )

    button.pack(side="left", padx=5)

# Save Processed Image Button
save_button = tk.Button(
    root,
    text="Save Processed Image",
    font=("Arial", 12, "bold"),
    bg="#28A745",
    fg="white",
    padx=20,
    pady=10,
    command=save_processed_image
)

save_button.pack(pady=10)


root.mainloop()
