import os
import cv2
import numpy as np

from sklearn.model_selection import train_test_split

# Project Root Folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset Paths
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "Face Mask Dataset")
WITH_MASK_PATH = os.path.join(DATASET_PATH, "with_mask")
WITHOUT_MASK_PATH = os.path.join(DATASET_PATH, "without_mask")

def load_dataset():

    images = []
    labels = []

    for image_name in os.listdir(WITH_MASK_PATH):
        image_path = os.path.join(WITH_MASK_PATH, image_name)

        image = cv2.imread(image_path)
        if image is None:
            continue

        image = cv2.resize(image, (128,128))

        images.append(image)
        labels.append(0)

    for image_name in os.listdir(WITHOUT_MASK_PATH):
        image_path = os.path.join(WITHOUT_MASK_PATH, image_name)

        image = cv2.imread(image_path)
        if image is None:
            continue

        image = cv2.resize(image, (128,128))

        images.append(image)
        labels.append(1)
        
    return np.array(images), np.array(labels)

