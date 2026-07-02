
import os
from sklearn.model_selection import train_test_split

from dataset import load_dataset
from model import build_model
images, labels = load_dataset()

X_train, X_test, y_train, y_test = train_test_split(
    images, 
    labels,
    test_size= 0.2,
    random_state= 42,
    stratify= labels
)

X_train= X_train.astype("float32")/255.0
X_test= X_test.astype("float32")/255.0

model = build_model()

history = model.fit(
    X_train,
    y_train,
    validation_data = (X_test, y_test),
    epochs = 10,
    batch_size= 32
)

test_loss, test_accuracy = model.evaluate(X_test,y_test)

print("Test Loss:", test_loss)
print("Test Accuracy:", test_accuracy)


os.makedirs("models", exist_ok=True)
model.save("models/mask_detector.keras")

print("Model saved to models/mask_detector.keras")