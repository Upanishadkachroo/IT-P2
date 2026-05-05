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

# Convert to 0/1 (important for labeling clarity)
binary = binary // 255

# -----------------------------
# Step 3: Connected Components
# -----------------------------
num_labels, labels = cv2.connectedComponents(binary.astype(np.uint8))

print("Number of components:", num_labels)

# -----------------------------
# Step 4: Normalize for Display
# -----------------------------
label_img = np.uint8(255 * labels / np.max(labels))

# -----------------------------
# Step 5: Display
# -----------------------------
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title("Binary Image")
plt.imshow(binary, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title("Connected Components")
plt.imshow(label_img, cmap='jet')  # colored visualization
plt.axis('off')

plt.tight_layout()
plt.show()