import os
import uuid
from flask import Flask, request, render_template, url_for
from werkzeug.utils import secure_filename

# Import ONLY the existing, already-completed prediction function.
# No changes are made to src/predict.py, model.py, dataset.py, or train.py.
from src.predict import predict_image

# ---------------------------------------------------------------------------
# App configuration
# ---------------------------------------------------------------------------
app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB upload limit

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename: str) -> bool:
    """Check extension against the allowed image types."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/", methods=["GET"])
def home():
    """Renders the upload page."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """
    Accepts an uploaded image, saves it to static/uploads/,
    runs the existing predict_image() pipeline, and renders
    the result on the same page.
    """
    if "image" not in request.files:
        return render_template("index.html", error="No file was uploaded.")

    file = request.files["image"]

    if file.filename == "":
        return render_template("index.html", error="No file selected.")

    if not allowed_file(file.filename):
        return render_template(
            "index.html",
            error="Unsupported file type. Please upload a PNG or JPG image.",
        )

    # Save with a unique filename to avoid collisions
    ext = file.filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    filename = secure_filename(unique_name)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    try:
        # Existing backend function — used exactly as provided.
        result, confidence = predict_image(filepath)
    except Exception as exc:  # noqa: BLE001
        return render_template(
            "index.html",
            error=f"Prediction failed: {exc}",
        )

    confidence_percent = round(float(confidence),2)
    image_url = url_for("static", filename=f"uploads/{filename}")

    return render_template(
        "index.html",
        result=result,
        confidence=confidence_percent,
        image_url=image_url,
    )


if __name__ == "__main__":
    app.run(debug=True)