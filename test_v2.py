import os
import numpy as np
import tensorflow as tf
from PIL import Image


MODEL_PATH = "model/bird_model_v2.keras"
CLASSES_PATH = "model/classes.npy"

IMAGE_SIZE = (128, 128)


print("=" * 60)
print("🐦 BirdAI V2 - Prediction Test")
print("=" * 60)


# ------------------------------------------------------------
# LOAD MODEL
# ------------------------------------------------------------

print("\nLoading V2 model...")

model = tf.keras.models.load_model(MODEL_PATH)

classes = np.load(
    CLASSES_PATH,
    allow_pickle=True
).tolist()

print("✅ Model loaded successfully.")

print("\nBird Classes:")

for index, name in enumerate(classes):
    print(f"{index} -> {name}")


# ------------------------------------------------------------
# ASK IMAGE PATH
# ------------------------------------------------------------

print("\n")

image_path = input(
    "Enter FULL path of a bird image: "
).strip().strip('"')


# ------------------------------------------------------------
# CHECK IMAGE
# ------------------------------------------------------------

if not os.path.exists(image_path):

    print("\n❌ Image not found!")
    print("Please check the path.")

    exit()


# ------------------------------------------------------------
# LOAD IMAGE
# ------------------------------------------------------------

print("\nProcessing image...")

image = Image.open(
    image_path
).convert("RGB")

image = image.resize(
    IMAGE_SIZE
)

image_array = np.array(
    image
) / 255.0

image_array = np.expand_dims(
    image_array,
    axis=0
)


# ------------------------------------------------------------
# PREDICTION
# ------------------------------------------------------------

predictions = model.predict(
    image_array,
    verbose=0
)[0]


# ------------------------------------------------------------
# SHOW ALL PREDICTIONS
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("📊 V2 MODEL PREDICTIONS")
print("=" * 60)

results = []

for index, probability in enumerate(predictions):

    results.append(
        (
            classes[index],
            float(probability * 100)
        )
    )


results.sort(
    key=lambda x: x[1],
    reverse=True
)


for name, confidence in results:

    print(
        f"{name:<25} -> {confidence:.2f}%"
    )


# ------------------------------------------------------------
# FINAL RESULT
# ------------------------------------------------------------

best_name = results[0][0]
best_confidence = results[0][1]


print("\n")
print("=" * 60)
print("🏆 FINAL PREDICTION")
print("=" * 60)

print(
    f"Bird       : {best_name}"
)

print(
    f"Confidence : {best_confidence:.2f}%"
)

print("=" * 60)