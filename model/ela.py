import os
from PIL import Image, ImageChops, ImageEnhance

def get_ela_features(image_path, quality=90):
    """
    Error Level Analysis (ELA)
    Detect JPEG compression inconsistencies.
    Saves a temporary re-compressed image, compares it, and returns stats.
    """
    try:
        original = Image.open(image_path).convert('RGB')
        
        # Save a compressed version
        temp_filename = image_path + '.temp.jpg'
        original.save(temp_filename, 'JPEG', quality=quality)
        
        # Open compressed version
        compressed = Image.open(temp_filename).convert('RGB')
        
        # Calculate ELA (absolute difference)
        ela_image = ImageChops.difference(original, compressed)
        
        # Enhance the difference to make it visible
        extrema = ela_image.getextrema()
        max_diff = max([ex[1] for ex in extrema])
        
        if max_diff == 0:
            max_diff = 1
            
        scale = 255.0 / max_diff
        ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
        
        # Cleanup
        if os.path.exists(temp_filename):
            os.remove(temp_filename)
        
        # Feature extraction (example returning basic Boolean for UI)
        # In a full model, this might save ela_image or extract vectors
        return True
    except Exception as e:
        print(f"Error in ELA: {e}")
        return False
