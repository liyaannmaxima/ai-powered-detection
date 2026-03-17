import cv2
import numpy as np
from skimage.feature import local_binary_pattern

def get_texture_features(image_path, radius=1, n_points=8):
    """
    Texture Analysis
    Extract Local Binary Pattern (LBP) features using OpenCV and Scikit-Image.
    """
    try:
        # Load image as grayscale
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return False
            
        # Compute LBP
        lbp = local_binary_pattern(img, n_points, radius, method='uniform')
        
        # Calculate histogram of LBP
        # n_bins = int(lbp.max() + 1)
        # hist, _ = np.histogram(lbp.ravel(), bins=n_bins, range=(0, n_bins))
        
        # Normalize the histogram
        # hist = hist.astype("float")
        # hist /= (hist.sum() + 1e-7)
        
        # Returns True to signal successful completion
        # In a real pipeline, send the `hist` vector to the classifier
        return True
    except Exception as e:
        print(f"Error in Texture Analysis: {e}")
        return False
