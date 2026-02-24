from flask import Flask, request, send_file, render_template
from PIL import Image
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESIZED_FOLDER = "resized"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESIZED_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resize", methods=["POST"])
def resize_image():
    file = request.files["image"]
    width = int(request.form["width"])
    height = int(request.form["height"])

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(RESIZED_FOLDER, file.filename)

    file.save(input_path)

    img = Image.open(input_path)
    img = img.resize((width, height))
    img.save(output_path)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
