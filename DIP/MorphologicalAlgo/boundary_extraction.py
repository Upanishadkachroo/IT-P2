import cv2
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load Image
# -----------------------------
img = cv2.imread('Test_2.jpg', 0)

if img is None:
    print("Error: Image not found!")
    exit()

# -----------------------------
# Step 2: Convert to Binary
# -----------------------------
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# -----------------------------
# Step 3: Define Structuring Element
# -----------------------------
kernel = np.ones((3, 3), np.uint8)

# -----------------------------
# Step 4: Erosion
# -----------------------------
eroded = cv2.erode(binary, kernel)

# -----------------------------
# Step 5: Boundary Extraction
# -----------------------------
boundary = cv2.subtract(binary, eroded)

# -----------------------------
# Step 6: Display
# -----------------------------
plt.figure(figsize=(6, 6))
plt.imshow(boundary, cmap='gray')
plt.title("Boundary Extraction")
plt.axis('off')
plt.show()