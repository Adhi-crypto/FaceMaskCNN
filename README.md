# FaceMaskCNN — AI-Based Face Mask Detection Using Deep Learning

An AI-powered face mask detection system that automatically classifies whether a person is **wearing a face mask or not** using a **Convolutional Neural Network (CNN)**.

The application provides **real-time predictions** through a modern web interface, allowing users to upload images and instantly receive the prediction along with a confidence score.

---

## What It Does

1. User uploads a face image
2. Image undergoes preprocessing (resizing and normalization)
3. CNN model extracts facial features
4. AI predicts **With Mask / Without Mask**
5. Prediction confidence is calculated
6. Results are displayed through an interactive web interface

---

## Features

- Automated face mask detection
- Custom CNN-based image classification
- Real-time prediction through Flask
- Image upload with preview
- Confidence score visualization
- Binary classification (With Mask / Without Mask)
- Responsive and modern user interface
- Secure file upload handling

---

## Tech Stack

| Layer | Technology |
|--------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Deep Learning | TensorFlow / Keras |
| Image Processing | OpenCV, NumPy |
| Machine Learning | CNN |
| Data Handling | Scikit-learn |

---

## Project Structure

```text
FaceMaskCNN/
│
├── dataset/
│   ├── with_mask/
│   └── without_mask/
│
├── models/
│   └── mask_detector.keras
│
├── src/
│   ├── dataset.py          # Dataset loading & preprocessing
│   ├── model.py            # CNN architecture
│   ├── train.py            # Model training
│   └── predict.py          # Image prediction
│
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
│
├── templates/
│   └── index.html
│
├── app.py                  # Flask application
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd FaceMaskCNN
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Train the CNN Model

```bash
python src/train.py
```

The trained model is automatically saved as:

```text
models/mask_detector.keras
```

---

### 5. Run the Web Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## Workflow

```text
Input Face Image
        │
        ▼
Image Upload
        │
        ▼
Image Preprocessing
(Resize + Normalize)
        │
        ▼
CNN Feature Extraction
        │
        ▼
Classification Layer
        │
        ▼
Prediction
(With Mask / Without Mask)
        │
        ▼
Confidence Score
        │
        ▼
Flask Web Application
```

---

## Model Performance

The CNN model is evaluated using:

- Accuracy
- Binary Cross-Entropy Loss
- Training Accuracy
- Validation Accuracy
- Test Accuracy

### Latest Performance

| Metric | Value |
|---------|-------|
| Test Accuracy | **92.65%** |
| Test Loss | **0.3282** |

---

## Input

Supported image formats:

- JPG
- JPEG
- PNG
- WEBP

---

## Output

The application provides:

- Face Mask Prediction
- Confidence Score
- Uploaded Image Preview
- Real-time Classification Result

---

## Screenshots

### Home Page
![Home Page](screenshots/home.png)

### With Mask Prediction
![With Mask](screenshots/with_mask.png)

### Without Mask Prediction
![Without Mask](screenshots/without_mask.png)

### Upload Interface

- Drag and drop image upload
- Image preview
- Responsive design

### Prediction Result

- Uploaded image display
- With Mask / Without Mask prediction
- Confidence progress bar
- Color-coded result visualization

---

## Future Improvements

- Data augmentation for improved generalization
- Transfer Learning (MobileNetV2 / EfficientNet)
- Webcam live face mask detection
- Multiple face detection in a single image
- Face localization before classification
- ONNX / TensorFlow Lite deployment
- Docker containerization
- Cloud deployment (Render / Railway / AWS)

---

## Research Domain

- Artificial Intelligence
- Deep Learning
- Computer Vision
- Image Classification
- Convolutional Neural Networks
- Healthcare AI
- Public Safety

---

## Learning Outcomes

This project demonstrates:

- Image preprocessing using OpenCV
- CNN model development using TensorFlow/Keras
- Binary image classification
- Model training and evaluation
- Flask web application development
- Integration of deep learning models into web applications
- End-to-end deployment of an AI solution

---

## License

This project is developed for academic and educational purposes.