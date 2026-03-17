import os
from .ela import get_ela_features
from .frequency import get_frequency_features
from .texture import get_texture_features
from .cnn_model import predict_with_cnn

def process_and_predict(filepath):
    # This acts as the pipeline coordinator
    
    # 1. Feature Extraction (For visualization or tabular models, if needed)
    ela_status = get_ela_features(filepath)
    freq_status = get_frequency_features(filepath)
    texture_status = get_texture_features(filepath)
    
    # 2. CNN Prediction (Using the actual image)
    prediction, confidence = predict_with_cnn(filepath)
    
    # Returning mock data until models are fully integrated
    return {
        'prediction': prediction,
        'confidence': f"{confidence:.2f}%",
        'ela_completed': ela_status,
        'freq_completed': freq_status,
        'texture_completed': texture_status,
        'filename': os.path.basename(filepath)
    }
