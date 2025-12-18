#!/usr/bin/env python3
"""
Cotton Disease Prediction Flask API
Deep Learning Model işlətərək xəstəlik klassifikasiyası
"""

from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
import io
from PIL import Image
import traceback

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Model konfigürasiyası
MODEL_PATH = 'model_resnet152V2.h5'  # GitHub repo-dan yükləyin
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}

# Siniflər
CLASS_NAMES = {
    0: {
        'name': 'Xəstə Pambıq Yarpağı',
        'name_en': 'Diseased Cotton Leaf',
        'code': 'diseased_leaf',
        'severity': 'medium'
    },
    1: {
        'name': 'Xəstə Pambıq Bitkiləsi',
        'name_en': 'Diseased Cotton Plant',
        'code': 'diseased_plant',
        'severity': 'high'
    },
    2: {
        'name': 'Sağlam Pambıq Yarpağı',
        'name_en': 'Fresh Cotton Leaf',
        'code': 'healthy_leaf',
        'severity': 'none'
    },
    3: {
        'name': 'Sağlam Pambıq Bitkiləsi',
        'name_en': 'Fresh Cotton Plant',
        'code': 'healthy_plant',
        'severity': 'none'
    }
}

# Modeli başlayın
model = None

def load_model_on_startup():
    """Startup zamanında modeli yüklə"""
    global model
    try:
        if os.path.exists(MODEL_PATH):
            print(f"✓ Loading model from {MODEL_PATH}...")
            model = load_model(MODEL_PATH)
            print("✓ Model loaded successfully!")
            print(f"  Input shape: {model.input_shape}")
            print(f"  Output shape: {model.output_shape}")
        else:
            print(f"⚠️  Model file not found: {MODEL_PATH}")
            print("     Download from: https://github.com/krishnaik06/Cotton-Disease-Prediction-Deep-Learning")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        traceback.print_exc()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path):
    """Şəkli modelin input formatına çevir"""
    img = image.load_img(image_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = x / 255.0  # Normalization
    x = np.expand_dims(x, axis=0)  # Batch dimension əlavə et
    return x

@app.route('/health', methods=['GET'])
def health_check():
    """API sağlamlığı yoxla"""
    return jsonify({
        'status': 'OK',
        'model_loaded': model is not None,
        'version': '1.0.0'
    })

@app.route('/classify', methods=['POST'])
def classify_disease():
    """
    Cotton xəstəliyini klassifikasiyon et
    POST /classify - multipart/form-data ilə şəkil göndər
    """
    try:
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Şəkil yoxla
        if 'image' not in request.files:
            return jsonify({'error': 'No image part in request'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: jpg, jpeg, png, gif'}), 400
        
        # Şəkli yüklə
        filename = secure_filename(file.filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Şəkli preprocess et
        x = preprocess_image(filepath)
        
        # Prediction
        preds = model.predict(x, verbose=0)
        
        # En yüksək confidence class
        predicted_class_idx = np.argmax(preds[0])
        confidence = float(preds[0][predicted_class_idx])
        
        # Bütün predictions
        all_predictions = {
            CLASS_NAMES[i]['code']: float(preds[0][i]) 
            for i in range(len(preds[0]))
        }
        
        predicted_class = CLASS_NAMES[predicted_class_idx]
        
        # Faylı sil (optional)
        if os.path.exists(filepath):
            os.remove(filepath)
        
        return jsonify({
            'success': True,
            'predicted_class': predicted_class_idx,
            'predicted_class_name': predicted_class['name'],
            'predicted_class_name_en': predicted_class['name_en'],
            'confidence': confidence,
            'confidence_percent': f"{confidence * 100:.2f}%",
            'severity': predicted_class['severity'],
            'is_diseased': predicted_class_idx < 2,
            'all_predictions': all_predictions,
            'timestamp': str(np.datetime64('now'))
        })
        
    except Exception as e:
        print(f"Error during classification: {e}")
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/info', methods=['GET'])
def get_info():
    """Model məlumatı"""
    return jsonify({
        'model_name': 'ResNet152V2 (Transfer Learning)',
        'framework': 'TensorFlow/Keras 2.2.0',
        'classes': {
            str(k): v['name'] + ' (' + v['name_en'] + ')'
            for k, v in CLASS_NAMES.items()
        },
        'input_size': 224,
        'input_channels': 3,
        'model_accuracy': '92-96%',
        'source': 'https://github.com/krishnaik06/Cotton-Disease-Prediction-Deep-Learning'
    })

@app.route('/', methods=['GET'])
def index():
    """API dokumentasiyası"""
    return jsonify({
        'name': 'Cotton Disease Prediction API',
        'version': '1.0.0',
        'endpoints': {
            'GET /': 'Bu səhifə',
            'GET /health': 'API sağlamlığı',
            'GET /info': 'Model məlumatı',
            'POST /classify': 'Şəkli klassifika et',
        },
        'usage': {
            'classify': {
                'method': 'POST',
                'url': '/classify',
                'content_type': 'multipart/form-data',
                'parameters': {
                    'image': 'Image file (jpg, jpeg, png, gif)'
                },
                'example': 'curl -X POST -F "image=@test.jpg" http://localhost:5000/classify'
            }
        }
    })

if __name__ == '__main__':
    # Model yükləyin
    load_model_on_startup()
    
    # API başlayın
    print("\n" + "="*50)
    print("🚀 Cotton Disease Prediction API Starting...")
    print("="*50)
    print("📍 Server: http://localhost:5000")
    print("📚 API Docs: http://localhost:5000/")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
