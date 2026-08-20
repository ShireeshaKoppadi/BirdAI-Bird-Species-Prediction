import os
import numpy as np
import tensorflow as tf

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint


# ============================================================
# BirdAI V2 - Transfer Learning Model
# ============================================================

print("=" * 60)
print("🐦 BirdAI V2 - Bird Species Prediction")
print("=" * 60)


# ============================================================
# SETTINGS
# ============================================================

DATASET_DIR = "dataset"
MODEL_DIR = "model"

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "bird_model_v2.keras"
)

CLASSES_PATH = os.path.join(
    MODEL_DIR,
    "classes.npy"
)

IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 15


os.makedirs(MODEL_DIR, exist_ok=True)


# ============================================================
# CHECK DATASET
# ============================================================

print("\nChecking dataset...\n")

classes = sorted([
    folder
    for folder in os.listdir(DATASET_DIR)
    if os.path.isdir(
        os.path.join(DATASET_DIR, folder)
    )
])

total_images = 0

for bird in classes:

    folder_path = os.path.join(
        DATASET_DIR,
        bird
    )

    count = len([
        file
        for file in os.listdir(folder_path)
        if file.lower().endswith(
            (".jpg", ".jpeg", ".png", ".webp")
        )
    ])

    total_images += count

    print(
        f"🐦 {bird}: {count} images"
    )


print(f"\nTotal images: {total_images}")
print(f"Classes: {len(classes)}")


if len(classes) != 5:

    print("\n❌ Expected 5 bird classes.")
    print("Found:", classes)
    exit()


# Save class names
np.save(
    CLASSES_PATH,
    np.array(classes)
)

print("\nClasses:")

for i, bird in enumerate(classes):

    print(
        f"{i} -> {bird}"
    )


# ============================================================
# DATA AUGMENTATION
# ============================================================

print("\nPreparing image generators...")

train_datagen = ImageDataGenerator(

    rescale=1.0 / 255.0,

    validation_split=0.2,

    rotation_range=20,

    width_shift_range=0.15,

    height_shift_range=0.15,

    zoom_range=0.20,

    shear_range=0.10,

    horizontal_flip=True,

    fill_mode="nearest"
)


# Training data
train_generator = train_datagen.flow_from_directory(

    DATASET_DIR,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="categorical",

    subset="training",

    shuffle=True,

    seed=42
)


# Validation data
validation_generator = train_datagen.flow_from_directory(

    DATASET_DIR,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="categorical",

    subset="validation",

    shuffle=False,

    seed=42
)


print("\nTraining images:",
      train_generator.samples)

print("Validation images:",
      validation_generator.samples)


# ============================================================
# MOBILE NET V2
# ============================================================

print("\nCreating MobileNetV2 model...")

base_model = MobileNetV2(

    weights="imagenet",

    include_top=False,

    input_shape=(
        IMAGE_SIZE[0],
        IMAGE_SIZE[1],
        3
    )
)


# Freeze pretrained layers
base_model.trainable = False


# ============================================================
# CLASSIFICATION HEAD
# ============================================================

x = base_model.output

x = GlobalAveragePooling2D()(x)

x = Dense(
    256,
    activation="relu"
)(x)

x = Dropout(
    0.4
)(x)

output = Dense(
    len(classes),
    activation="softmax"
)(x)


model = Model(
    inputs=base_model.input,
    outputs=output
)


# ============================================================
# COMPILE
# ============================================================

model.compile(

    optimizer=Adam(
        learning_rate=0.0005
    ),

    loss="categorical_crossentropy",

    metrics=[
        "accuracy"
    ]
)


print("\nModel created successfully.")

model.summary()


# ============================================================
# CALLBACKS
# ============================================================

callbacks = [

    EarlyStopping(

        monitor="val_accuracy",

        patience=4,

        restore_best_weights=True
    ),

    ReduceLROnPlateau(

        monitor="val_loss",

        factor=0.3,

        patience=2,

        min_lr=0.00001
    ),

    ModelCheckpoint(

        MODEL_PATH,

        monitor="val_accuracy",

        save_best_only=True
    )
]


# ============================================================
# TRAINING
# ============================================================

print("\n")
print("=" * 60)
print("🚀 TRAINING STARTED")
print("=" * 60)

history = model.fit(

    train_generator,

    validation_data=validation_generator,

    epochs=EPOCHS,

    callbacks=callbacks
)


# ============================================================
# SAVE MODEL
# ============================================================

print("\n")
print("=" * 60)
print("💾 SAVING MODEL")
print("=" * 60)

model.save(
    MODEL_PATH
)


np.save(
    CLASSES_PATH,
    np.array(classes)
)


print("\n✅ Training completed!")

print(
    f"✅ Model saved to: {MODEL_PATH}"
)

print(
    f"✅ Classes saved to: {CLASSES_PATH}"
)


# ============================================================
# FINAL ACCURACY
# ============================================================

if "accuracy" in history.history:

    train_accuracy = (
        history.history["accuracy"][-1]
        * 100
    )

    print(
        f"\nTraining Accuracy: "
        f"{train_accuracy:.2f}%"
    )


if "val_accuracy" in history.history:

    validation_accuracy = (
        history.history["val_accuracy"][-1]
        * 100
    )

    print(
        f"Validation Accuracy: "
        f"{validation_accuracy:.2f}%"
    )


print("\n")
print("=" * 60)
print("🐦 BirdAI V2 READY")
print("=" * 60)