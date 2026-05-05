import cv2
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load Image
# -----------------------------
img = cv2.imread('Test_3.png', 0)

if img is None:
    print("Error: Image not found!")
    exit()

# -----------------------------
# Step 2: Convert to Binary
# -----------------------------
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# -----------------------------
# Step 3: Initialize Skeleton
# -----------------------------
skeleton = np.zeros(binary.shape, np.uint8)

# Structuring element (cross shape)
element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))

# -----------------------------
# Step 4: Iterative Thinning
# -----------------------------
done = False

while not done:
    eroded = cv2.erode(binary, element)
    temp = cv2.dilate(eroded, element)
    temp = cv2.subtract(binary, temp)
    skeleton = cv2.bitwise_or(skeleton, temp)
    binary = eroded.copy()

    if cv2.countNonZero(binary) == 0:
        done = True

# -----------------------------
# Step 5: Display
# -----------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Original Binary")
plt.imshow(img, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Skeleton (Thinning)")
plt.imshow(skeleton, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()