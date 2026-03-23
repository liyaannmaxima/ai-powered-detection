import os
from .ela import get_ela_features
from .frequency import get_frequency_features
from .texture import get_texture_features
from .cnn_model import predict_with_cnn
from .video import extract_frame

VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.mkv'}

def process_and_predict(filepath):
    # This acts as the pipeline coordinator
    
    # Check if the file is a video
    _, ext = os.path.splitext(filepath)
    is_video = ext.lower() in VIDEO_EXTENSIONS
    
    analysis_path = filepath
    temp_frame = None
    
    if is_video:
        # Extract a frame for analysis
        temp_frame = extract_frame(filepath)
        if temp_frame:
            analysis_path = temp_frame
    
    # 1. Feature Extraction (For visualization or tabular models, if needed)
    ela_status = get_ela_features(analysis_path)
    freq_status = get_frequency_features(analysis_path)
    texture_status = get_texture_features(analysis_path)
    
    # 2. CNN Prediction (Using the actual image or extracted frame)
    prediction, confidence = predict_with_cnn(analysis_path)
    
    # Cleanup temporary frame if it was created
    if temp_frame and os.path.exists(temp_frame):
        try:
            os.remove(temp_frame)
        except:
            pass
            
    # Returning data
    return {
        'prediction': prediction,
        'confidence': f"{confidence:.2f}%",
        'ela_completed': ela_status,
        'freq_completed': freq_status,
        'texture_completed': texture_status,
        'filename': os.path.basename(filepath),
        'is_video': is_video
    }
