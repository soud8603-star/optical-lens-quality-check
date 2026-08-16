import cv2
import numpy as np
import glob

chessboard_size = (9, 6)

# Create an array filled with zeros
objp = np.zeros((chessboard_size[0] * chessboard_size[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:chessboard_size[0], 0:chessboard_size[1]].T.reshape(-1, 2)

objpoints = []
imgpoints = []

images = glob.glob("chessboard_images/*jpg")
print(f"Found{len(images)} images")

# Termination criteria for corner sub-pixel refinement
criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

for fname in images:
    # Read the image
    img = cv2.imread(fname)

    if img is None:
        print(f"Failed to read image, skipping：{fname}")
        continue

    # Convert to grayscale — speeds up the corner detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    ret, corners = cv2.findChessboardCorners(gray, chessboard_size, None)

    # Only store the data if the corners were successfully found
    if ret:
        objpoints.append(objp)
        corners_refined = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        imgpoints.append(corners_refined)
        cv2.drawChessboardCorners(img, chessboard_size, corners_refined, ret)
        cv2.imshow('Chessboard Corners', img)
        cv2.waitKey(300)
    else:
        print(f"Chessboard corners not found in:{fname}")

# Close all OpenCV windows
cv2.destroyAllWindows()

print(f"Successfully detected corners in {len(objpoints)} / {len(images)}")

"""
Compute the camera calibration parameters.
"""

# Get image size from the first image (all calibration images should share the same size)
sample_img = cv2.imread(images[0])
if sample_img is None:
    raise FileNotFoundError(f"Could not read image：{images[0]}")
img_size = (sample_img.shape[1], sample_img.shape[0])

# Use all collected corner data to compute the camera intrinsics and distortion coefficients
ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
    objpoints, imgpoints, img_size, None, None
)

print("\nCalibration complete!")
print("Camera matrix:\n", camera_matrix)
print("Distortion coefficients:\n", dist_coeffs)


"""
Apply the calibration to correct a real photo.
"""

# Load a test image to demonstrate the correction
test_img = cv2.imread(images[0])
if test_img is None:
    raise FileNotFoundError(f"Could not read image：{images[0]}")
h, w = test_img.shape[:2]

# Compute the optimal camera matrix (removes black borders where possible)
new_camera_matrix, roi = cv2.getOptimalNewCameraMatrix(
    camera_matrix, dist_coeffs, (w, h), 1, (w, h)
)

# Perform the actual distortion correction
undistorted_img = cv2.undistort(test_img, camera_matrix, dist_coeffs, None, new_camera_matrix)

# Stack the original and corrected images side by side for comparison
comparison = np.hstack((test_img, undistorted_img))
cv2.imshow('Before (Left) vs After (Right)', comparison)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save the results to disk
cv2.imwrite('undistorted_result.jpg', undistorted_img)
cv2.imwrite('comparison_result.jpg', comparison)
print("Saved corrected image: undistorted_result.jpg")
print("Saved before/after comparison image：comparison_result.jpg")