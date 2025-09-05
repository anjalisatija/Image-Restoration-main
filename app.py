from flask import Flask, render_template, jsonify, send_from_directory
import threading
import cv2
import numpy as np
import os
from sensors import get_sensor_data  # Import the sensor simulation function

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sensor_data')
def sensor_data():
    sensors = get_sensor_data()
    return jsonify(sensors)

# Serve images from the static folder
@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)

def capture_and_save_images():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        input_image = cv2.resize(frame, (256, 256))
        deteriorated_image = input_image + np.random.normal(0, 10, input_image.shape)
        deteriorated_image = np.clip(deteriorated_image, 0, 255)

        # Save images
        cv2.imwrite('static/input.jpg', input_image)
        cv2.imwrite('static/deteriorated.jpg', deteriorated_image)
        cv2.imwrite('static/restored.jpg', deteriorated_image)  # Placeholder for restoration

if __name__ == '__main__':
    flask_thread = threading.Thread(target=app.run, kwargs={'debug': True, 'use_reloader': False})
    flask_thread.start()

    capture_and_save_images()  # Start capturing and saving images
