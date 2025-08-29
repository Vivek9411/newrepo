from flask import Flask, request, jsonify, render_template_string
import os

app = Flask(__name__)

# Directory to save uploaded files
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Simple upload form for testing in browser
UPLOAD_FORM = """
<!doctype html>
<title>Upload File</title>
<h1>Upload a File</h1>
<form method="POST" enctype="multipart/form-data" action="/upload">
  <input type="file" name="file">
  <input type="submit" value="Upload">
</form>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(UPLOAD_FORM)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    # Save the file to the uploads folder
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    return jsonify({"message": "File uploaded successfully", "path": filepath}), 200


if __name__ == "__main__":
    # Run on local network so other devices on Wi-Fi can access
    app.run(host="0.0.0.0", port=5000, debug=True)
