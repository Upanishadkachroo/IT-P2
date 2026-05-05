import cv2
import numpy as np
import matplotlib.pyplot as plt
import pywt

# -----------------------------
# Step 1: Load Image
# -----------------------------
img = cv2.imread('Test_2.jpg', 0)  # Make sure image is in same folder

if img is None:
    print("Error: Image not found!")
    exit()

# -----------------------------
# Step 2: DFT
# -----------------------------
dft = np.fft.fft2(img)
dft_shift = np.fft.fftshift(dft)
magnitude_spectrum = 20 * np.log(np.abs(dft_shift) + 1)

# -----------------------------
# Step 3: DCT
# -----------------------------
img_float = np.float32(img) / 255.0
dct = cv2.dct(img_float)

# -----------------------------
# Step 4: DWT
# -----------------------------
coeffs = pywt.dwt2(img, 'haar')
LL, (LH, HL, HH) = coeffs

# -----------------------------
# Step 5: Plot Results
# -----------------------------
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(2, 3, 2)
plt.imshow(magnitude_spectrum, cmap='gray')
plt.title('DFT Magnitude')
plt.axis('off')

plt.subplot(2, 3, 3)
plt.imshow(dct, cmap='gray')
plt.title('DCT')
plt.axis('off')

plt.subplot(2, 3, 4)
plt.imshow(LL, cmap='gray')
plt.title('DWT - LL')
plt.axis('off')

plt.subplot(2, 3, 5)
plt.imshow(LH, cmap='gray')
plt.title('DWT - LH')
plt.axis('off')

plt.subplot(2, 3, 6)
plt.imshow(HH, cmap='gray')
plt.title('DWT - HH')
plt.axis('off')

plt.tight_layout()
plt.show()