import matplotlib.pyplot as plt
import numpy as np

# 1. Load the .npy array
spec = np.load("./LiveSpecs/blues lick 2.mp3.npy")

# Optional: Squeeze extra dimensions if shape is (1, Freq, Time) or (Freq, Time, 1)
spec = np.squeeze(spec)

# Optional: Convert complex STFT to magnitude, or linear amplitude to decibels (dB)
if np.iscomplexobj(spec):
  spec = np.abs(spec)
# Uncomment the line below if your values are linear power/amplitude rather than already in dB:
# spec = 10 * np.log10(np.maximum(spec, 1e-10))

# 2. Plot the spectrogram
plt.figure(figsize=(10, 4))
# origin='lower' puts low frequencies at the bottom instead of upside-down
plt.imshow(spec, aspect="auto", origin="lower", cmap="magma")
plt.colorbar(label="Magnitude / dB")
plt.title("Spectrogram")
plt.xlabel("Time Frames")
plt.ylabel("Frequency Bins")
plt.tight_layout()
plt.show()
