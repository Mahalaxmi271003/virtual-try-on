from flask import Flask, request, jsonify
from PIL import Image
import os

app = Flask(__name__)

UPLOAD_FOLDER = "data/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return jsonify({
        "project": "Virtual Try-On",
        "status": "running",
        "model": "IDM-VTON / VITON-HD"
    })


@app.route("/try-on", methods=["POST"])
def try_on():

    if "person_image" not in request.files:
        return jsonify({
            "error": "Person image is required"
        }), 400

    if "garment_image" not in request.files:
        return jsonify({
            "error": "Garment image is required"
        }), 400

    person = request.files["person_image"]
    garment = request.files["garment_image"]

    person_path = os.path.join(
        UPLOAD_FOLDER,
        "person.jpg"
    )

    garment_path = os.path.join(
        UPLOAD_FOLDER,
        "garment.jpg"
    )

    person.save(person_path)
    garment.save(garment_path)

    # Image preprocessing
    person_img = Image.open(
        person_path
    ).convert("RGB")

    garment_img = Image.open(
        garment_path
    ).convert("RGB")

    person_img = person_img.resize(
        (512, 512)
    )

    garment_img = garment_img.resize(
        (512, 512)
    )

    person_img.save(person_path)
    garment_img.save(garment_path)

    return jsonify({
        "status": "success",
        "message": "Images uploaded and preprocessed successfully"
    })


if __name__ == "__main__":
    app.run(debug=True)