import os
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import models, transforms, datasets
from torch.utils.data import DataLoader

# Configuration
DATA_DIR = "./dataset" # Should contain 'Real' and 'Fake' subfolders
MODEL_SAVE_PATH = "./models/resnet_finetuned.pth"
BATCH_SIZE = 32
EPOCHS = 10
LEARNING_RATE = 0.001

def main():
    print("Setting up training pipeline...")
    
    # 1. Device configuration
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    # 2. Data transforms (Augmentation for training, standard for validation)
    data_transforms = {
        'train': transforms.Compose([
            transforms.RandomResizedCrop(224),
            transforms.RandomHorizontalFlip(),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ]),
        'val': transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ]),
    }

    # If dataset not found, create dummy folders so code doesn't crash on inspection
    if not os.path.exists(DATA_DIR):
        print(f"Dataset not found at {DATA_DIR}. Creating placeholder hierarchy.")
        os.makedirs(os.path.join(DATA_DIR, 'train', 'Real'), exist_ok=True)
        os.makedirs(os.path.join(DATA_DIR, 'train', 'Fake'), exist_ok=True)
        os.makedirs(os.path.join(DATA_DIR, 'val', 'Real'), exist_ok=True)
        os.makedirs(os.path.join(DATA_DIR, 'val', 'Fake'), exist_ok=True)
        print("Please add images to these folders before running training.")
        return

    # Attempt to load datasets
    try:
        image_datasets = {x: datasets.ImageFolder(os.path.join(DATA_DIR, x), data_transforms[x]) 
                          for x in ['train', 'val']}
        dataloaders = {x: DataLoader(image_datasets[x], batch_size=BATCH_SIZE, shuffle=True, num_workers=4) 
                       for x in ['train', 'val']}
        dataset_sizes = {x: len(image_datasets[x]) for x in ['train', 'val']}
        class_names = image_datasets['train'].classes
    except Exception as e:
        print(f"Error loading datasets: {e}")
        return

    print(f"Classes: {class_names}")

    # 3. Model setup
    model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
    num_ftrs = model.fc.in_features
    # Binary classification
    model.fc = nn.Linear(num_ftrs, 2)
    model = model.to(device)

    # 4. Loss and Optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.SGD(model.parameters(), lr=LEARNING_RATE, momentum=0.9)
    scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=7, gamma=0.1)

    # 5. Training loop
    best_acc = 0.0

    for epoch in range(EPOCHS):
        print(f'Epoch {epoch}/{EPOCHS - 1}')
        print('-' * 10)

        for phase in ['train', 'val']:
            if phase == 'train':
                model.train()
            else:
                model.eval()

            running_loss = 0.0
            running_corrects = 0

            # Iterate over data
            for inputs, labels in dataloaders[phase]:
                inputs, labels = inputs.to(device), labels.to(device)

                optimizer.zero_grad()

                # Forward
                with torch.set_grad_enabled(phase == 'train'):
                    outputs = model(inputs)
                    _, preds = torch.max(outputs, 1)
                    loss = criterion(outputs, labels)

                    # Backward + optimize only if in training phase
                    if phase == 'train':
                        loss.backward()
                        optimizer.step()

                # Statistics
                running_loss += loss.item() * inputs.size(0)
                running_corrects += torch.sum(preds == labels.data)
            
            if phase == 'train':
                scheduler.step()

            epoch_loss = running_loss / dataset_sizes[phase]
            epoch_acc = running_corrects.double() / dataset_sizes[phase]

            print(f'{phase} Loss: {epoch_loss:.4f} Acc: {epoch_acc:.4f}')

            # deep copy the model
            if phase == 'val' and epoch_acc > best_acc:
                best_acc = epoch_acc
                torch.save(model.state_dict(), MODEL_SAVE_PATH)

    print()
    print(f'Training complete. Best val Acc: {best_acc:4f}')
    print(f'Model saved to {MODEL_SAVE_PATH}')

if __name__ == '__main__':
    main()
