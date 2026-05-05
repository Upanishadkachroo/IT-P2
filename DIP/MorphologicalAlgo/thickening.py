import cv2
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load Image
# -----------------------------
img = cv2.imread('Test_1.jpg', 0)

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
# Step 4: Thickening using Dilation
# -----------------------------
thick = cv2.dilate(binary, kernel, iterations=2)

# -----------------------------
# Step 5: Display
# -----------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Original Binary")
plt.imshow(binary, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Thickened Image")
plt.imshow(thick, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()