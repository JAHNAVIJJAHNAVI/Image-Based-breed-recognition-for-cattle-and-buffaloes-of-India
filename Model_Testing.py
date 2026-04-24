from keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array, load_img
import os
import cv2
import PIL
import numpy as np
import tensorflow as tf
from tensorflow import keras
import matplotlib.pyplot as plt
from tensorflow.keras import layers, regularizers
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.utils import plot_model
from sklearn.metrics import confusion_matrix, classification_report
from tensorflow.keras.models import Sequential, load_model, model_from_json


train_dir ='dataset/train'
test_dir = 'dataset/test'
IMG_SIZE = (256, 256)
BATCH_SIZE = 16

train_gen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.3
    )
val_gen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.3
    ) 

train_set = train_gen.flow_from_directory(
    'dataset/train/',
    subset = 'training',
    class_mode = 'binary',
    target_size = IMG_SIZE,
    batch_size = 8
)


val_set = val_gen.flow_from_directory(
  'dataset/test/',
   subset = 'validation',
   class_mode = 'binary',
   target_size = IMG_SIZE,
   batch_size = 8
   )

class_indices=train_set.class_indices
print(train_set.class_indices)

def predict(model, images):
    img_array = tf.keras.preprocessing.image.img_to_array(images)
    img_array = tf.expand_dims(img_array, 0)
    predictions = model.predict(img_array)    
    print("Function Predictions : ", predictions)
    #predicted_class = test_set.classes[np.argmax(predictions[0])]
    #confidence = round(100 * (np.max(predictions[0])), 2)
    return predictions

#scores = model.evaluate(test_set, batch_size=32, verbose=2)
#content\256 x 256\test\caries\wc1_0.jpg
img_path='dataset/test/mehsana/img51.jpg'
image = load_img(img_path)
newmodel = load_model('Breed_Detection.h5')
predictions = predict(newmodel, image)

# Reverse the dictionary to map index to class name
indices_to_classes = {v: k for k, v in class_indices.items()}
print(indices_to_classes)

# Get the prediction array for the first (and only) image in the batch
prediction_array = predictions[0]

# Combine class names and probabilities into a list of tuples and sort by percentage
results = []
for i, probability in enumerate(prediction_array):
    class_name = indices_to_classes[i]
    percentage = probability * 100
    results.append((class_name, percentage))

# Sort results by percentage in descending order
results.sort(key=lambda x: x[1], reverse=True)

print("Prediction Results (Percentage Wise):")
for class_name, percentage in results:
    print(f"* {class_name}: {percentage:.2f}%")

# Get the class with the highest probability
predicted_class_index = np.argmax(prediction_array)
predicted_class_name = indices_to_classes[predicted_class_index]
highest_percentage = prediction_array[predicted_class_index] * 100

print(f"\nOverall Predicted Class: {predicted_class_name} ({highest_percentage:.2f}%)")