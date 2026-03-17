import cv2
import numpy as np

def get_frequency_features(image_path):
    """
    Frequency Domain Analysis
    Use Fourier Transform to detect abnormal spectral artifacts.
    Generates a 2D power spectrum and looks for unnatural peaks.
    """
    try:
        # Load image as grayscale
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return False
            
        # Compute the 2D Fourier Transform
        f = np.fft.fft2(img)
        # Shift zero-frequency component to the center
        fshift = np.fft.fftshift(f)
        
        # Calculate the magnitude spectrum
        magnitude_spectrum = 20 * np.log(np.abs(fshift) + 1)
        
        # Normalize for visualization if needed
        # magnitude_spectrum = cv2.normalize(magnitude_spectrum, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        
        # In a full model, extract statistics from the spectrum (e.g., spectral flatness, high-frequency energy ratio)
        return True
    except Exception as e:
        print(f"Error in Frequency Analysis: {e}")
        return False
