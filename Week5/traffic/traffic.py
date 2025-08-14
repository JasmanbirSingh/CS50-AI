import cv2
import numpy as np
import os
import sys
import tensorflow as tf

from sklearn.model_selection import train_test_split

EPOCHS = 10
IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
TEST_SIZE = 0.4


def main():

    # Check command-line arguments
    if len(sys.argv) not in [2, 3]:
        sys.exit("Usage: python traffic.py data_directory [model.h5]")

    # Get image arrays and labels for all image files
    images, labels = load_data(sys.argv[1])

    # Split data into training and testing sets
    labels = tf.keras.utils.to_categorical(labels)
    x_train, x_test, y_train, y_test = train_test_split(
        np.array(images), np.array(labels), test_size=TEST_SIZE
    )

    # Get a compiled neural network
    model = get_model()

    # Fit model on training data
    model.fit(x_train, y_train, epochs=EPOCHS)

    # Evaluate neural network performance
    model.evaluate(x_test,  y_test, verbose=2)

    # Save model to file
    if len(sys.argv) == 3:
        filename = sys.argv[2]
        model.save(filename)
        print(f"Model saved to {filename}.")


def load_data(data_dir):
    # Define arrays to store the images and respectively labels
    images = []
    labels = []
    
    # Iterate through every subfolder
    for folder in os.listdir(data_dir):
        # Iterate through every file
        for file in os.listdir(os.path.join(data_dir, folder)):
            # Modify the image as needed and store it
            images.append(cv2.resize(cv2.imread(os.path.join(data_dir, folder, file)), (IMG_WIDTH, IMG_HEIGHT)))
            labels.append(int(folder))
    
    return (images, labels)


def get_model():
    # Create the neural network
    model = tf.keras.models.Sequential([
        # Convolutional layer 1
        tf.keras.layers.Conv2D(
            32, (4, 4), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
        ),

        # Convolutional layer 2
        tf.keras.layers.Conv2D(
            32, (4, 4), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
        ),

        # Max-pooling layer 1
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),

        # Flattening input before passing into hidden layer(s)
        tf.keras.layers.Flatten(),

        # Hidden layer 1
        tf.keras.layers.Dense(512, activation="relu"),
        tf.keras.layers.Dropout(0.3),

        # Output layers
        tf.keras.layers.Dense(NUM_CATEGORIES, activation="softmax")
    ])

    # Compiling the model
    model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
    )

    return model



if __name__ == "__main__":
    main()
