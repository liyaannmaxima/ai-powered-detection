import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

def get_model(model_path=None):
    """
    Loads a ResNet50 model modified for binary classification.
    """
    # Load ResNet50
    model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
    num_ftrs = model.fc.in_features
    # Binary classification: Real (0) vs Fake (1)
    model.fc = nn.Linear(num_ftrs, 2)
    
    if model_path and torch.cuda.is_available():
        # Load weights if available
        try:
            model.load_state_dict(torch.load(model_path))
            model.eval()
        except:
            pass
            
    return model

# Define standard ImageNet transforms
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

def predict_with_cnn(image_path, model=None):
    """
    Deep Learning Model Prediction
    Predict whether an image is Real or Fake using CNN.
    """
    try:
        # For a full implementation, `model` would be kept in memory
        if model is None:
            # instantiate generic (untrained on fake detection) just for demo
            model = get_model()
            model.eval()
        
        # Load and preprocess image
        image = Image.open(image_path).convert('RGB')
        input_tensor = transform(image)
        input_batch = input_tensor.unsqueeze(0) # Create mini-batch
        
        # Move to GPU if available
        device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
        model = model.to(device)
        input_batch = input_batch.to(device)
        
        # Predict
        with torch.no_grad():
            output = model(input_batch)
            
        # Get probabilities
        probabilities = torch.nn.functional.softmax(output[0], dim=0)
        
        # Index 0: Fake, Index 1: Real (Alphabetical sorting by ImageFolder)
        fake_prob = probabilities[0].item() * 100
        real_prob = probabilities[1].item() * 100
        
        # Threshold logic
        if fake_prob > 50.0:
            return "Fake", round(fake_prob, 2)
        else:
            return "Real", round(real_prob, 2)
            
    except Exception as e:
        print(f"Error in CNN inference: {e}")
        # Default mock response on error
        return "Error", 0.0
