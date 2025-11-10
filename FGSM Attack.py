import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
# Define the LeNet neural network architecture
model = keras.Sequential(
 [
 layers.InputLayer(input_shape=(28, 28)),
 layers.Reshape(target_shape=(28, 28, 1)),
 layers.Conv2D(filters=6, kernel_size=(3, 3),
activation='relu'),
 layers.AveragePooling2D(),
 layers.Conv2D(filters=16, kernel_size=(3, 3),
activation='relu'),
 layers.AveragePooling2D(),
 layers.Flatten(),
 layers.Dense(units=120, activation='relu'),
 layers.Dense(units=84, activation='relu'),
 layers.Dense(units=10, activation='softmax'),
 ]
)
# Define a function to perform the FGSM attack
def fgsm_attack(model, x, epsilon):
 x_adv = tf.Variable(x.reshape((1, 28, 28, 1)))
 y_true = tf.constant(y_test[image_index].reshape((1, 10)),
dtype=tf.float32)
 # Generate adversarial perturbation using FGSM
 with tf.GradientTape() as tape:
 predictions = model(inputs)
 loss = keras.losses.categorical_crossentropy(y_true, prediction)
# Calculate gradient of loss with respect to input
 gradient = tape.gradient(loss, x_adv)
 # Calculate sign of gradient
 signed_grad = tf.sign(gradient)
 # Add perturbation to inputs
 x_adv.assign_add(epsilon * signed_grad)
 x_adv_array = x_adv.numpy()
 return x_adv_array
# Example usage
epsilon = 0.1
model = LeNet()
# Train model normally...
# Evaluate model normally...
# Generate perturbed examples using the FGSM attack
(x_train, y_train), (x_test, y_test) =
keras.datasets.mnist.load_data()
x_train = x_train.astype('float32') / 255
x_test = x_test.astype('float32') / 255
y_train = keras.utils.to_categorical(y_train, 10)
y_test = keras.utils.to_categorical(y_test, 10)
perturbed_inputs = fgsm_attack(model, inputs, epsilon)
