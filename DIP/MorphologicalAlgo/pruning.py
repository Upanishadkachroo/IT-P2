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

# (Optional but typical) If you already have a skeleton, use that instead:
# binary = skeleton_image

# -----------------------------
# Step 3: Structuring Element
# -----------------------------
kernel = np.ones((3, 3), np.uint8)

# -----------------------------
# Step 4: Pruning (Opening)
# -----------------------------
# Opening = Erosion followed by Dilation
pruned = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

# -----------------------------
# Step 5: Display
# -----------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Input (Binary/Skeleton)")
plt.imshow(binary, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Pruned Output")
plt.imshow(pruned, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()