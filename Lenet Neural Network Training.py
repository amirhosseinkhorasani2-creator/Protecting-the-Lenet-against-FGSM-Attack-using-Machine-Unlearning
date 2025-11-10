import keras
from keras.models import Sequential
from keras.layers import Dense, Dropout
from keras.layers import Flatten, MaxPooling2D, Conv2D
def LeNet(input_shape, num_classes):
 model = Sequential()
 model.add(Conv2D(32, kernel_size=(3,3), activation='relu',
input_shape=(28,28,1)) )
 model.add(Conv2D(64, kernel_size=(3,3),
activation='relu'))
 model.add(MaxPooling2D(pool_size=(2,2)))
 model.add(Dropout(0.25))
 model.add(Flatten())
 model.add(Dense(128, activation='relu'))
 model.add(Dropout(0.5))
 model.add(Dense(n_classes, activation='softmax'))
return model
