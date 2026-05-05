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
# Step 3: Find Contours
# -----------------------------
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# -----------------------------
# Step 4: Create Blank Image
# -----------------------------
hull_img = np.zeros_like(binary)

# -----------------------------
# Step 5: Compute Convex Hull
# -----------------------------
for cnt in contours:
    hull = cv2.convexHull(cnt)
    cv2.drawContours(hull_img, [hull], -1, 255, -1)

# -----------------------------
# Step 6: Display
# -----------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.title("Original Binary")
plt.imshow(binary, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Convex Hull")
plt.imshow(hull_img, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()