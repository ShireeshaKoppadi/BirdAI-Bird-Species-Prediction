import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ==========================================
# BIRDAI - BIRD SPECIES MODEL TRAINING
# ==========================================

DATASET_DIR = "dataset"
MODEL_DIR = "model"

IMG_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 10

os.makedirs(MODEL_DIR, exist_ok=True)

print("=" * 60)
print("🐦 BirdAI - Bird Species Prediction")
print("=" * 60)

# ------------------------------------------
# Check dataset
# ------------------------------------------

bird_classes = [
    "Cattle_Egret",
    "Common_Kingfisher",
    "House_Crow",
    "Indian_Peacock",
    "Indian_Roller"
]

print("\nChecking dataset...\n")

total_images = 0

for bird in bird_classes:

    folder = os.path.join(DATASET_DIR, bird)

    if not os.path.exists(folder):
        print(f"❌ Folder missing: {bird}")
        continue

    images = [
        f for f in os.listdir(folder)
        if f.lower().endswith(
            (".jpg", ".jpeg", ".png", ".webp")
        )
    ]

    print(f"🐦 {bird}: {len(images)} images")

    total_images += len(images)

print(f"\nTotal images: {total_images}")

if total_images == 0:
    print("\n❌ No images found in dataset!")
    print("Please check the dataset folders.")
    exit()

# ------------------------------------------
# Image preprocessing
# ------------------------------------------

datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=15,
    width_shift_range=0.1,
    height_shift_range=0.1,
    zoom_range=0.15,
    horizontal_flip=True
)

train_data = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True
)

validation_data = datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False
)

# ------------------------------------------
# Class names
# ------------------------------------------

class_names = list(train_data.class_indices.keys())

print("\nClasses detected:")

for i, name in enumerate(class_names):
    print(f"{i} -> {name}")

np.save(
    os.path.join(MODEL_DIR, "classes.npy"),
    np.array(class_names)
)

# ------------------------------------------
# CNN MODEL
# ------------------------------------------

print("\nCreating CNN model...\n")

model = models.Sequential([

    layers.Input(shape=(128, 128, 3)),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D((2, 2)),

    layers.Flatten(),

    layers.Dense(128, activation="relu"),
    layers.Dropout(0.5),

    layers.Dense(
        len(class_names),
        activation="softmax"
    )
])

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# ------------------------------------------
# TRAIN
# ------------------------------------------

print("\n" + "=" * 60)
print("🚀 TRAINING STARTED")
print("=" * 60)

history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS
)

# ------------------------------------------
# SAVE MODEL
# ------------------------------------------

model_path = os.path.join(
    MODEL_DIR,
    "bird_model.keras"
)

model.save(model_path)

print("\n" + "=" * 60)
print("🎉 TRAINING COMPLETED!")
print("=" * 60)

print("\n✅ Model saved:")
print(model_path)

print("\n✅ Classes saved:")
print(os.path.join(MODEL_DIR, "classes.npy"))

print("\n🐦 Bird classes:")

for bird in class_names:
    print(" -", bird)