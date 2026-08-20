import os
import numpy as np
import tensorflow as tf
from PIL import Image

MODEL_PATH = "model/bird_model.keras"
CLASSES_PATH = "model/classes.npy"

print("\n========================================")
print("🐦 BirdAI - Model Prediction Test")
print("========================================")

# Load model
print("\nLoading model...")

model = tf.keras.models.load_model(MODEL_PATH)

classes = np.load(
    CLASSES_PATH,
    allow_pickle=True
).tolist()

print("✅ Model loaded successfully.")

print("\nBird Classes:")
for i, bird in enumerate(classes):
    print(f"{i} -> {bird}")


# Ask image path
image_path = input(
    "\nEnter the FULL path of a bird image: "
).strip().strip('"')


# Check file
if not os.path.exists(image_path):

    print("\n❌ Image not found!")
    print("Check the image path.")
    exit()


# Load image
print("\nProcessing image...")

image = Image.open(
    image_path
).convert("RGB")

image = image.resize(
    (128, 128)
)

image_array = np.array(
    image
) / 255.0

image_array = np.expand_dims(
    image_array,
    axis=0
)


# Prediction
predictions = model.predict(
    image_array,
    verbose=0
)[0]


# Create results
results = []

for i, probability in enumerate(predictions):

    confidence = float(
        probability * 100
    )

    results.append(
        (
            classes[i],
            confidence
        )
    )


# Sort highest to lowest
results.sort(
    key=lambda x: x[1],
    reverse=True
)


print("\n========================================")
print("📊 MODEL PREDICTION PROBABILITIES")
print("========================================")

for bird, confidence in results:

    print(
        f"{bird:25} -> {confidence:.2f}%"
    )


print("\n========================================")
print("🏆 FINAL PREDICTION")
print("========================================")

print(
    f"Bird       : {results[0][0]}"
)

print(
    f"Confidence : {results[0][1]:.2f}%"
)

print("========================================")