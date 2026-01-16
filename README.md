# Satellite Image Edge Detection

This project performs edge detection on satellite images using OpenCV's Canny edge detection algorithm.

## Features

- Loads and processes satellite images
- Applies Canny edge detection to identify edges and boundaries
- Displays original and processed images side-by-side using matplotlib

## Requirements

- Python 3.13+
- opencv-python
- matplotlib

## Installation

Install the required packages:

```bash
pip install opencv-python matplotlib
```

## Usage

Run the script:

```bash
python satellite.py
```

The script will:
1. Load the satellite image from `images/telstar.jpg`
2. Apply Canny edge detection with thresholds of 30 and 60
3. Display both the original and edge-detected images in a matplotlib window

## Project Structure

```
sattellite_image/
├── satellite.py          # Main script
├── images/
│   └── telstar.jpg      # Satellite image
└── README.md            # This file
```

## How It Works

The script uses OpenCV's `cv2.Canny()` function to detect edges in the image. The Canny algorithm works by:
1. Converting the image to grayscale
2. Applying Gaussian blur to reduce noise
3. Finding intensity gradients
4. Using double thresholding to identify strong and weak edges
5. Tracking edges by hysteresis

The two threshold values (30 and 60) control the sensitivity of edge detection.
