import cv2
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load Image
# -----------------------------
image = cv2.imread('Test_3.png', 0)

if image is None:
    print("Error: Image not found!")
    exit()

# -----------------------------
# Step 2: Convert to Binary
# -----------------------------
_, binary = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)

# IMPORTANT: Convert to 0 and 1 (required for hit-or-miss)
binary = binary // 255

# -----------------------------
# Step 3: Define Structuring Element
# -----------------------------
# 1  → foreground (must match)
# 0  → background (must match)
# -1 → don't care

kernel = np.array([
    [0, 1, 0],
    [1, -1, 1],
    [0, 1, 0]
], dtype=np.int8)

# -----------------------------
# Step 4: Apply Hit-or-Miss
# -----------------------------
hitmiss = cv2.morphologyEx(binary, cv2.MORPH_HITMISS, kernel)

# Convert back to 0–255 for display
hitmiss = hitmiss * 255
binary_display = binary * 255

# -----------------------------
# Step 5: Display
# -----------------------------
plt.figure(figsize=(8, 6))

plt.subplot(1, 2, 1)
plt.title('Binary Image')
plt.imshow(binary_display, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title('Hit-or-Miss Output')
plt.imshow(hitmiss, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()