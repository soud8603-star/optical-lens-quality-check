# Optical Lens Image Quality Inspection Project

## Motivation

This project simulates a key step in the optical lens quality inspection pipeline used in production lines, implementing camera calibration and distortion correction using OpenCV. This technique is a fundamental part of evaluating optical lens quality, and is widely used in camera modules, smartphone lenses, and other optical components — both in production-line inspection and downstream image processing systems.

This is the first module of an ongoing project. Future work will add an MTF (Modulation Transfer Function) resolution test module and a biomedical imaging analysis module, building toward a complete optical image quality analysis toolkit.

## Current Module: Camera Distortion Correction

### Overview

Using multiple chessboard calibration images captured from different angles, this module computes the camera's intrinsic parameters (focal length, optical center) and distortion coefficients, then applies them to correct lens distortion (barrel/pincushion distortion) in a given photo.

### Pipeline

1. **Corner detection**: Reads multiple chessboard images and detects internal corners using `cv2.findChessboardCorners`, then refines them to sub-pixel accuracy with `cv2.cornerSubPix`
2. **Camera calibration**: Uses `cv2.calibrateCamera` to compare the theoretical and detected corner coordinates across all images, computing the camera intrinsic matrix and distortion coefficients
3. **Distortion correction**: Computes an optimized camera matrix with `cv2.getOptimalNewCameraMatrix`, then applies `cv2.undistort` to correct the image
4. **Output**: Generates a before/after comparison image and saves the results to disk

### Results

The image below shows the original photo (left) and the distortion-corrected result (right). Notice how the curved edges in the original are straightened after correction:

![Before and after comparison](comparison_result.jpg)

## Requirements

```
Python 3.x
opencv-python
numpy
matplotlib
```

Install dependencies:
```bash
pip install opencv-python numpy matplotlib
```

## Usage

1. Place chessboard calibration images in the `chessboard_images/` folder (this project uses OpenCV's official standard test image set)
2. Run the main script:
```bash
python calibration.py
```
3. The script displays the detected corners for each image in sequence, then shows a before/after comparison window at the end
4. Results are automatically saved as `undistorted_result.jpg` (corrected image only) and `comparison_result.jpg` (before/after comparison)

## File Structure

```
.
├── calibration.py          # Main script: camera calibration and distortion correction
├── download_samples.py     # Downloads OpenCV's official chessboard test images
├── chessboard_images/      # Chessboard calibration images
├── comparison_result.jpg   # Before/after comparison image
├── undistorted_result.jpg  # Corrected result image
└── README.md
```

## Roadmap

This project is under active development. The next phase will add an MTF resolution test module and a biomedical imaging analysis module.

## Technical Highlights

- Practical application of the camera calibration mathematical model (not just calling functions — every coordinate transformation step is understood and implemented deliberately)
- End-to-end OpenCV image processing pipeline
- Data processing workflow designed with optical component inspection in mind
