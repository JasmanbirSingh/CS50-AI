## First Model

``` python
model = tf.keras.models.Sequential([
    # Convolutional layer 1
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
    ),

    # Max-pooling layer 1
    tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),

    # Flattening input before passing into hidden layer(s)
    tf.keras.layers.Flatten(),

    # Hidden layer 1
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.5),

    # Output layers
    tf.keras.layers.Dense(NUM_CATEGORIES, activation="softmax")
])
```

I started by following the model from the lecture very closely, but received abysmal results.  
```
333/333 - 1s - 3ms/step - accuracy: 0.0556 - loss: 3.5009
```

## Modifying hidden layers

My first idea to try and increase accuracy was simply adding another hidden layer. Unfortunately, this seemed to have almost no positive effect.  
Next, I removed the second hidden layer and instead doubled the number of nodes in the first one, which had the dramatic effect of improving my accuracy tenfold.  

``` python
model = tf.keras.models.Sequential([
    # Convolutional layer 1
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
    ),

    # Max-pooling layer 1
    tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),

    # Flattening input before passing into hidden layer(s)
    tf.keras.layers.Flatten(),

    # Hidden layer 1
    tf.keras.layers.Dense(256, activation="relu"),
    tf.keras.layers.Dropout(0.5),

    # Output layers
    tf.keras.layers.Dense(NUM_CATEGORIES, activation="softmax")
])
```

```
333/333 - 1s - 3ms/step - accuracy: 0.5619 - loss: 1.4238
```

After further experimenting with various combinations of number of neurons and number of hidden layers, i noticed that 2 hidden layers seemed to perform significantly worse than 1 in almost all cases. This made me realize that the dropout was the next hyperparameter that i needed to adjust.


## Dropout


Reducing dropout made the network perform much better. This was especially noticeable in the case of double layer networks, but they still lagged behind networks with a large single layer by about 6%.  
After some experimentation, I eventually settled on the following model:
```python
model = tf.keras.models.Sequential([
    # Convolutional layer 1
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
    ),

    # Max-pooling layer 1
    tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),

    # Flattening input before passing into hidden layer(s)
    tf.keras.layers.Flatten(),

    # Hidden layer 1
    tf.keras.layers.Dense(512, activation="relu"),
    tf.keras.layers.Dropout(0.2),

    # Output layers
    tf.keras.layers.Dense(NUM_CATEGORIES, activation="softmax")
    ])
```

```
333/333 - 2s - 6ms/step - accuracy: 0.9287 - loss: 0.5130
```


## Convolution and Max-pooling

Increasing the pool size led to decrease in the time taken per step, but also led to a decrease in accuracy, and so I decided against it.

Adding a second convolutional layer before the pooling layer led to an increase in accuracy until epoch 10, but the accuracy dropped on the testing set to 92%.  
To account for this, I increased the dropout to 0.3, which led to the following code and results.
```python
model = tf.keras.models.Sequential([
    # Convolutional layer 1
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
    ),

    # Convolutional layer 2
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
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
```

```
333/333 - 1s - 4ms/step - accuracy: 0.9592 - loss: 0.2254
```
Increasing the number of filters led to a slight increase in accuracy at the cost of much greater time taken, but increasing the size of the filter led to an increase in accuracy at very little cost in time taken.


## Final model

After incorporating all of the aforementioned changes, I ended up with the following model and results.

```python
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
```

```
333/333 - 1s - 4ms/step - accuracy: 0.9674 - loss: 0.2048
```