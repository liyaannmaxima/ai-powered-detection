# AI Powered Detection of Media Manipulation

A full-stack AI web application designed to detect AI-generated or digitally manipulated images using a multi-modal approach.

## 🌟 Features

- **Error Level Analysis (ELA)**: Detects inconsistencies in JPEG compression rates.
- **Frequency Domain Analysis**: Uses Fourier Transforms to locate unnatural repeating spectral artifacts common in GANs.
- **Texture Analysis**: Extracts Local Binary Patterns (LBP) to evaluate spatial relationships.
- **Deep Learning CNN**: A ResNet50 classifier fine-tuned to differentiate Real vs. Fake images based on the extracted feature maps.
- **Modern User Interface**: Responsive glassmorphism frontend for seamless image uploads.

## 🚀 Quick Start (Local Run)

1. **Clone or Download** this repository.
2. **Create a Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Flask App**:
   ```bash
   python app.py
   ```
5. Open your browser and navigate to `http://127.0.0.1:5000`

## 🐳 Deployment (Docker)

To deploy the application in a production environment using Docker:

1. **Build the Image**:
   ```bash
   docker build -t ai-media-detector .
   ```
2. **Run the Container**:
   ```bash
   docker run -p 5000:5000 ai-media-detector
   ```

## 🧠 Training

To fine-tune the ResNet50 model on your own dataset of Real and Fake images:
1. Place your dataset into the `dataset/` directory grouped by `train/Real`, `train/Fake`, `val/Real`, and `val/Fake`.
2. Run the training script:
   ```bash
   python train.py
   ```
3. The newly trained model will be saved as `models/resnet_finetuned.pth`.

## 📁 Directory Structure

- `app.py`: Main Flask application.
- `model/`: Contains modules for ELA, Frequency, Texture, and CNN inference.
- `train.py`: PyTorch script to fine-tune the classification model.
- `templates/` & `static/`: Frontend HTML, CSS, and JS assets.
