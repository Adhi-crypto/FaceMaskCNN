import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load model only once
model = load_model("models\mask_detector.keras")


def predict_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None

    image = cv2.resize(image, (128, 128))
    image = image.astype("float32") / 255.0

    image = np.expand_dims(image, axis=0)

    prediction = model.predict(image)[0][0]

    if prediction < 0.5:
        return "With Mask", (1 - prediction) * 100
    else:
        return "Without Mask", prediction * 100