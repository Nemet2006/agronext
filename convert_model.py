#!/usr/bin/env python3
"""
Cotton Disease Model Converter
.h5 formatındakı Keras modelini TensorFlow Lite formatına çevir
"""

import tensorflow as tf
from tensorflow.keras.models import load_model
import os
import sys

# GitHub repo-dan modeli yükləmək üçün
def convert_h5_to_tflite(h5_model_path, output_tflite_path):
    """
    H5 modelini TFLite formatına çevir
    """
    print(f"Loading model from: {h5_model_path}")
    
    # H5 modelini yükləyin
    model = load_model(h5_model_path)
    
    print("Model loaded successfully!")
    print(f"Model input shape: {model.input_shape}")
    print(f"Model output shape: {model.output_shape}")
    
    # Convertor hazırlayın
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.target_spec.supported_ops = [
        tf.lite.OpsSet.TFLITE_BUILTINS,
        tf.lite.OpsSet.SELECT_TF_OPS
    ]
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    
    # Konvertasiya edin
    print("Converting to TFLite format...")
    tflite_model = converter.convert()
    
    # TFLite modelini saxlayın
    os.makedirs(os.path.dirname(output_tflite_path), exist_ok=True)
    with open(output_tflite_path, 'wb') as f:
        f.write(tflite_model)
    
    print(f"✓ Model successfully converted and saved to: {output_tflite_path}")
    print(f"✓ Model size: {len(tflite_model) / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    # Model yolları
    h5_path = "model_resnet152V2.h5"
    tflite_path = "assets/models/cotton_disease_model.tflite"
    
    if len(sys.argv) > 1:
        h5_path = sys.argv[1]
    if len(sys.argv) > 2:
        tflite_path = sys.argv[2]
    
    if not os.path.exists(h5_path):
        print(f"ERROR: Model file not found: {h5_path}")
        print("\nUsage: python convert_model.py <h5_model_path> [output_tflite_path]")
        sys.exit(1)
    
    convert_h5_to_tflite(h5_path, tflite_path)
