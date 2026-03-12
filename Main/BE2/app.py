from flask import Flask, request, jsonify
from ultralytics import YOLO
import io
from PIL import Image

# Initialize the Flask app
app = Flask(__name__)

# Load the trained YOLOv8 model once when the app starts
MODEL_PATH = "best.pt" # Assuming best.pt is in the same directory
model = YOLO(MODEL_PATH)

# Define the prediction endpoint
@app.route("/predict", methods=["POST"])
def predict():
    # Check if a file was uploaded in the request
    if 'file' not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files['file']
    
    try:
        # Read the image file from the request
        img_bytes = file.read()
        img = Image.open(io.BytesIO(img_bytes))
        
        # Run inference on the image
        results = model(img)
        
        # Extract the predictions
        predictions = []
        for r in results:
            for box in r.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                breed_name = model.names[class_id]
                
                predictions.append({
                    "breed": breed_name,
                    "confidence": confidence
                })

        # Return the results as a JSON response
        return jsonify({"predictions": predictions}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Run the server on localhost
    app.run(host='0.0.0.0', port=5000, debug=True)