import cv2
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load image
# -----------------------------
img = cv2.imread('Test_2.jpg', 0)

if img is None:
    print("Error: Image not found!")
    exit()

# -----------------------------
# Step 2: Convert to binary inverse
# -----------------------------
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)

# -----------------------------
# Step 3: Create mask for flood fill
# -----------------------------
h, w = binary.shape
mask = np.zeros((h + 2, w + 2), np.uint8)

# -----------------------------
# Step 4: Flood fill from seed point
# -----------------------------
filled = binary.copy()
cv2.floodFill(filled, mask, (0, 0), 255)

# -----------------------------
# Step 5: Invert flood-filled image
# -----------------------------
filled_inv = cv2.bitwise_not(filled)

# -----------------------------
# Step 6: Combine with original
# -----------------------------
result = binary | filled_inv

# -----------------------------
# Step 7: Display
# -----------------------------
plt.figure(figsize=(10, 5))

plt.subplot(1, 3, 1)
plt.title("Binary Image")
plt.imshow(binary, cmap='gray')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.title("Flood Filled")
plt.imshow(filled, cmap='gray')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.title("Region Filled Result")
plt.imshow(result, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()