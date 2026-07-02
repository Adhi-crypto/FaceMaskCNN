import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

def build_model():

    model = Sequential()

    model.add(
        Conv2D(
            filters= 32,
            kernel_size= (3,3),
            activation= "relu",
            input_shape= (128,128,3)
        )
    )

    model.add(
        MaxPooling2D(pool_size = (2,2))
    )

    model.add(Flatten())

    model.add(
        Dense(
            128,
            activation= "relu"
        )
    )

    model.add(
        Dense(
            1,
            activation="sigmoid"
        )
    )

    model.compile(
        optimizer= "adam",
        loss = "binary_crossentropy",
        metrics  = ["accuracy"]
    )

    return model

