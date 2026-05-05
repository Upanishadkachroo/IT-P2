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
# SPATIAL DOMAIN FILTERS
# -----------------------------

# Gaussian Blur (smoothing)
gaussian = cv2.GaussianBlur(img, (5, 5), 0)

# Median Filter (noise removal)
median = cv2.medianBlur(img, 5)

# Sharpening Filter
kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])
sharpen = cv2.filter2D(img, -1, kernel)

# -----------------------------
# FREQUENCY DOMAIN FILTERS
# -----------------------------

# DFT
dft = np.fft.fft2(img)
dft_shift = np.fft.fftshift(dft)

rows, cols = img.shape
crow, ccol = rows // 2, cols // 2

# -------- Low Pass Filter --------
mask_low = np.zeros((rows, cols), np.uint8)
mask_low[crow-30:crow+30, ccol-30:ccol+30] = 1

fshift_low = dft_shift * mask_low
img_back = np.fft.ifft2(np.fft.ifftshift(fshift_low))
img_back = np.abs(img_back)

# -------- High Pass Filter --------
mask_high = np.ones((rows, cols), np.uint8)
mask_high[crow-30:crow+30, ccol-30:ccol+30] = 0

fshift_high = dft_shift * mask_high
img_high = np.fft.ifft2(np.fft.ifftshift(fshift_high))
img_high = np.abs(img_high)

# -----------------------------
# Display Results
# -----------------------------
plt.figure(figsize=(10, 8))

plt.subplot(2, 3, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(2, 3, 2)
plt.imshow(gaussian, cmap='gray')
plt.title('Gaussian')
plt.axis('off')

plt.subplot(2, 3, 3)
plt.imshow(median, cmap='gray')
plt.title('Median')
plt.axis('off')

plt.subplot(2, 3, 4)
plt.imshow(sharpen, cmap='gray')
plt.title('Sharpen')
plt.axis('off')

plt.subplot(2, 3, 5)
plt.imshow(img_back, cmap='gray')
plt.title('Low Pass')
plt.axis('off')

plt.subplot(2, 3, 6)
plt.imshow(img_high, cmap='gray')
plt.title('High Pass')
plt.axis('off')

plt.tight_layout()
plt.show()