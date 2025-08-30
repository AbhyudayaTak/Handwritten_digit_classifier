# Handwritten Digit Recognition

This project is a real-time handwritten digit recognizer using a Convolutional Neural Network (CNN) trained on the MNIST dataset. The application allows users to draw digits on a Pygame canvas and predicts the digit using a trained model.

## Features
- Draw digits using your mouse on a black canvas
- Real-time prediction and display of the digit
- Red bounding box and label for each detected digit
- Save drawn images for debugging (optional)

## Files
- `app.py`: Main application for drawing and digit recognition
- `bestmodel.h5`: Trained Keras model for digit classification
- `model.ipynb`: Jupyter notebook for training the CNN model
- `requirements.txt`: Python dependencies

## How to Run
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the application:**
   ```bash
   python app.py
   ```
3. **Draw digits:**
   - Hold and drag the mouse to draw a digit
   - Release the mouse to see the prediction and bounding box
   - Press 'n' to clear the canvas

## Requirements
- Python 3.x
- pygame
- numpy
- keras
- tensorflow
- opencv-python

## Model Training
- The model is trained on the MNIST dataset using a CNN architecture in `model.ipynb`.
- The trained model is saved as `bestmodel.h5` and loaded in `app.py` for predictions.

## Notes
- For best results, draw digits similar to MNIST style (centered, thick strokes).
- You can retrain or fine-tune the model using your own data in `model.ipynb`.

## License
MIT License
