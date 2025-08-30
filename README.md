# Handwritten Digit Recognition with Deep Learning and Pygame

A real-time handwritten digit recognition system combining deep learning (Keras/TensorFlow) and an interactive Pygame interface. Users can draw digits on a virtual whiteboard, and the app instantly predicts and displays the digit with a stylish red bounding box.
̀
## Demo
![Demo Screenshot](image.png)

## Key Highlights
- **Achieved 98%+ accuracy** on MNIST test set using a custom CNN architecture
- **Live prediction**: Draw digits with your mouse and see instant results
- **Advanced preprocessing**: Centering, binarization, Gaussian blur for robust recognition
- **Modern UI**: Pygame-powered canvas with dynamic bounding boxes and labels
- **Automated training pipeline**: Early stopping and model checkpointing for optimal performance

## How to Run
1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Train the model (optional)**
   - Run `model.ipynb` to retrain and save `bestmodel.h5`
3. **Start the digit recognizer**
   ```bash
   python app.py
   ```
4. **Usage**
   - Draw digits with your mouse
   - Release mouse to predict
   - Press 'n' to clear the canvas

## Technologies Used
- Python 3.x
- Pygame (for UI and drawing)
- Keras & TensorFlow (for deep learning)
- OpenCV (for image preprocessing)
- Numpy

## Project Structure
- `app.py` — Pygame app for drawing and prediction
- `model.ipynb` — Jupyter notebook for model training
- `bestmodel.h5` — Trained CNN model
- `requirements.txt` — Dependencies
- `README.md` — Project documentation
- `image.png` — Demo screenshot

## Achievements
- Real-time digit recognition with <100ms latency
- Robust to variations in handwriting and stroke thickness
- Modular codebase for easy extension (e.g., multi-digit, color support)

## License
MIT License

---
*Created: August 2025*
