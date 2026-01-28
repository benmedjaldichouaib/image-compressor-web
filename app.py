from flask import Flask, render_template, request, send_file
from PIL import Image
import io

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]
        quality = int(request.form.get("quality", 50))  # Default 50
        img = Image.open(file)

        # Compress image with selected quality
        img_io = io.BytesIO()
        img.save(img_io, "JPEG", quality=quality)
        img_io.seek(0)
        return send_file(img_io, mimetype="image/jpeg", as_attachment=True, download_name="compressed.jpg")
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
