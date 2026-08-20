import os
import numpy as np
import tensorflow as tf

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from PIL import Image

from bird_details import get_bird_details


# ==========================================
# FLASK APP
# ==========================================

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
AUDIO_FOLDER = "static/audio"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ==========================================
# MODEL
# ==========================================

MODEL_PATH = "model/bird_model_v2.keras"
CLASSES_PATH = "model/classes.npy"

model = None
class_names = []


def load_model_files():

    global model
    global class_names

    if os.path.exists(MODEL_PATH):

        model = tf.keras.models.load_model(MODEL_PATH)

        print("Bird model loaded successfully.")

    else:

        print("Model not found.")
        print("Please run train.py first.")

    if os.path.exists(CLASSES_PATH):

        class_names = np.load(
            CLASSES_PATH,
            allow_pickle=True
        ).tolist()

        print("Classes loaded:")
        print(class_names)


load_model_files()


# ==========================================
# FIND BIRD AUDIO
# ==========================================

def find_bird_audio(predicted_class):

    folder_name = predicted_class

    folder_path = os.path.join(
        AUDIO_FOLDER,
        folder_name
    )

    if not os.path.exists(folder_path):
        return None

    supported_audio = [
        ".mp3",
        ".wav",
        ".ogg",
        ".m4a"
    ]

    for filename in os.listdir(folder_path):

        if filename.lower().endswith(
            tuple(supported_audio)
        ):

            return (
                "/static/audio/"
                + folder_name
                + "/"
                + filename
            )

    return None


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ==========================================
# PREDICTION
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    if model is None:

        return render_template(
            "index.html",
            error="AI model is not available. Please train the model first."
        )

    if "bird_image" not in request.files:

        return render_template(
            "index.html",
            error="Please select a bird image."
        )

    file = request.files["bird_image"]

    if file.filename == "":

        return render_template(
            "index.html",
            error="Please select an image."
        )

    filename = secure_filename(
        file.filename
    )

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    file.save(file_path)

    # ======================================
    # IMAGE PROCESSING
    # ======================================

    image = Image.open(
        file_path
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

    # ======================================
    # AI PREDICTION
    # ======================================

    predictions = model.predict(
        image_array,
        verbose=0
    )[0]

    # --------------------------------------
    # Top 3 predictions
    # --------------------------------------

    top_indices = np.argsort(
        predictions
    )[::-1][:3]

    top_predictions = []

    for index in top_indices:

        bird_class = class_names[
            int(index)
        ]

        bird_confidence = float(
            predictions[index] * 100
        )

        bird_info = get_bird_details(
            bird_class
        )

        top_predictions.append({

            "name": bird_info["name"],

            "confidence": round(
                bird_confidence,
                2
            )

        })

    # --------------------------------------
    # Main prediction
    # --------------------------------------

    predicted_index = int(
        top_indices[0]
    )

    confidence = float(
        predictions[predicted_index] * 100
    )

    predicted_class = class_names[
        predicted_index
    ]

    # ======================================
    # BIRD DETAILS
    # ======================================

    details = get_bird_details(
        predicted_class
    )

    # ======================================
    # AUDIO
    # ======================================

    audio_path = find_bird_audio(
        predicted_class
    )

    # ======================================
    # CONFIDENCE LEVEL
    # ======================================

    if confidence >= 90:

        confidence_level = "Very High Confidence"

    elif confidence >= 70:

        confidence_level = "High Confidence"

    elif confidence >= 50:

        confidence_level = "Moderate Confidence"

    else:

        confidence_level = "Low Confidence"

    # ======================================
    # RESULT
    # ======================================

    return render_template(

        "index.html",

        prediction=details["name"],

        confidence=round(
            confidence,
            2
        ),

        confidence_level=confidence_level,

        scientific_name=details[
            "scientific_name"
        ],

        description=details[
            "description"
        ],

        habitat=details[
            "habitat"
        ],

        food=details[
            "food"
        ],

        sound=details[
            "sound"
        ],

        top_predictions=top_predictions,

        audio_path=audio_path,

        image_path="/" + file_path.replace(
            "\\",
            "/"
        )

    )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )