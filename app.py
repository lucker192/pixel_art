import base64
from io import BytesIO
from flask import Flask, render_template, request, send_file
from PIL import Image

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/save", methods=["POST"])
def save_image():
    data = request.json.get("image")
    header, encoded = data.split(",", 1)
    data_bytes = base64.b64decode(encoded)

    image = Image.open(BytesIO(data_bytes))

    new_width = image.width * 32
    new_height = image.height * 32
    resized_image = image.resize((new_width, new_height), Image.Resampling.NEAREST)

    img_io = BytesIO()
    resized_image.save(img_io, "PNG")
    img_io.seek(0)

    return send_file(img_io, mimetype="image/png", as_attachment=True, download_name="super_pixel_art.png")


if __name__ == "__main__":
    app.run(debug=True,port = 8001)
