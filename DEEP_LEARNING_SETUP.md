# 🤖 Cotton Disease Prediction - Deep Learning Setup

## Qısa Özət

Bu proyekt **GitHub**-dan Cotton Disease Deep Learning modelini istifadə edərək pambıq xəstəliklərini real-time klassifikasiya edən mobil Flutter uygulamasıdır.

### Modelin Xüsusiyyətləri:
- **Framework**: TensorFlow/Keras 2.2.0
- **Model Architecture**: ResNet152V2 (Transfer Learning)
- **Siniflər**: 4 (Xəstə Yarpaq, Xəstə Bitki, Sağlam Yarpaq, Sağlam Bitki)
- **Input Size**: 224×224 RGB
- **Accuracy**: 92-96% (Validation Dataset)
- **Repository**: https://github.com/krishnaik06/Cotton-Disease-Prediction-Deep-Learning

---

## 📋 Tələb olunan Fayllar

### 1. **Model Weights Yükləyin** (GitHub repo-dan)

```bash
# Repository klonlayin
git clone https://github.com/krishnaik06/Cotton-Disease-Prediction-Deep-Learning.git

# Model fayllarını kopyalayın (proyektə)
copy Cotton-Disease-Prediction-Deep-Learning/model_resnet152V2.h5 .
copy Cotton-Disease-Prediction-Deep-Learning/model_resnet50.h5 . (optional)
copy Cotton-Disease-Prediction-Deep-Learning/model_inception.h5 . (optional)
```

### 2. **Python Dependency-ləri Quraşdırın**

```bash
# Requirements faylı yaradın
pip install tensorflow==2.2.0
pip install keras
pip install flask
pip install werkzeug
pip install pillow
pip install numpy
```

---

## 🚀 İstifadə

### A. **API Serverini Başlatın (Backend)**

```bash
# Terminal açın
cd c:\Users\User\OneDrive\Desktop\cottonscan

# API serverini başlat
python api_server.py

# Çıxış:
# ==================================================
# 🚀 Cotton Disease Prediction API Starting...
# ==================================================
# 📍 Server: http://localhost:5000
# 📚 API Docs: http://localhost:5000/
# ==================================================
```

### B. **Flutter App-ını Çalıştırın (Frontend)**

Başqa bir terminal açın:

```bash
# Models faylını yüklə
python convert_model.py model_resnet152V2.h5 assets/models/cotton_disease_model.tflite

# Flutter app-ını çalıştır
flutter run -d chrome
```

---

## 🔌 API Endpoints

### 1. **Health Check**
```bash
GET http://localhost:5000/health

Response:
{
  "status": "OK",
  "model_loaded": true,
  "version": "1.0.0"
}
```

### 2. **Modeli Klassifika Et**
```bash
POST http://localhost:5000/classify
Content-Type: multipart/form-data

Request:
- image: [image file]

Response:
{
  "success": true,
  "predicted_class": 1,
  "predicted_class_name": "Xəstə Pambıq Bitkiləsi",
  "predicted_class_name_en": "Diseased Cotton Plant",
  "confidence": 0.94,
  "confidence_percent": "94%",
  "severity": "high",
  "is_diseased": true,
  "all_predictions": {
    "diseased_leaf": 0.05,
    "diseased_plant": 0.94,
    "healthy_leaf": 0.01,
    "healthy_plant": 0.00
  },
  "timestamp": "2025-12-18T10:30:45.123456"
}
```

### 3. **Model Məlumatı**
```bash
GET http://localhost:5000/info

Response:
{
  "model_name": "ResNet152V2 (Transfer Learning)",
  "framework": "TensorFlow/Keras 2.2.0",
  "classes": {
    "0": "Xəstə Pambıq Yarpağı (Diseased Cotton Leaf)",
    "1": "Xəstə Pambıq Bitkiləsi (Diseased Cotton Plant)",
    "2": "Sağlam Pambıq Yarpağı (Fresh Cotton Leaf)",
    "3": "Sağlam Pambıq Bitkiləsi (Fresh Cotton Plant)"
  },
  "input_size": 224,
  "input_channels": 3,
  "model_accuracy": "92-96%"
}
```

---

## 🏗️ Arxitektur

```
┌─────────────────┐
│  Flutter App    │
│  (Web/Mobile)   │
└────────┬────────┘
         │
         │ HTTP/REST
         │ (image upload)
         ▼
┌─────────────────────┐
│  Python API Server  │
│  (Flask)            │
└────────┬────────────┘
         │
         │ Load/Predict
         │
         ▼
┌─────────────────────┐
│  TensorFlow Model   │
│  (ResNet152V2)      │
│  - Input: 224×224   │
│  - Output: 4 classes│
└─────────────────────┘
```

---

## 📊 Klassifikasiya Nəticələri

### Xəstə Pambıq Yarpağı (Diseased Leaf)
```
Giriş: Pambıq yarpağının xəstə fotosu
Çıxış: 
- Siniflənmə: "Xəstə Pambıq Yarpağı"
- İnamlılıq: ~92%
- Severity: Medium (Orta)
- Tövsiyələr: Fungisid spray, Infeksiyonun izlənməsi
```

### Xəstə Pambıq Bitkiləsi (Diseased Plant)
```
Giriş: Bütün pambıq bitkisinin xəstə fotosu
Çıxış:
- Siniflənmə: "Xəstə Pambıq Bitkiləsi"
- İnamlılıq: ~94%
- Severity: High (Yüksək)
- Tövsiyələr: TƏCİLİ müalicə, Bitki izolasiyası
```

### Sağlam Pambıq Yarpağı (Healthy Leaf)
```
Giriş: Sağlam pambıq yarpağının fotosu
Çıxış:
- Siniflənmə: "Sağlam Pambıq Yarpağı"
- İnamlılıq: ~96%
- Severity: None (Yox)
- Tövsiyələr: Cari idarəçiliyi davam ettir
```

### Sağlam Pambıq Bitkiləsi (Healthy Plant)
```
Giriş: Sağlam pambıq bitkisinin fotosu
Çıxış:
- Siniflənmə: "Sağlam Pambıq Bitkiləsi"
- İnamlılıq: ~95%
- Severity: None (Yox)
- Tövsiyələr: Preventiv mədbərlər al
```

---

## 🔧 Debugging

### Model Yüklənməyir?
```bash
# Faylın yerini yoxlayın
dir model_resnet152V2.h5

# Python-u test et
python -c "import tensorflow as tf; print(tf.__version__)"
```

### API Çalışmır?
```bash
# Port başqa proses tərəfində istifadə olunur?
netstat -ano | findstr :5000

# Port serbəst edin və yenidən başlayın
```

### Flutter App Model Bulamır?
```bash
# assets/models/ folderini yaratın
mkdir assets/models
python convert_model.py model_resnet152V2.h5 assets/models/cotton_disease_model.tflite
```

---

## 📚 Referenslər

- **Original Repository**: https://github.com/krishnaik06/Cotton-Disease-Prediction-Deep-Learning
- **TensorFlow Documentation**: https://www.tensorflow.org/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Flutter Documentation**: https://flutter.dev/

---

## ✅ Yoxlama Siyahısı

- [ ] Model faylını GitHub repo-dan yüklə
- [ ] Python dependency-ləri quraşdır
- [ ] API serverini başlat
- [ ] `/health` endpoint-ini test et
- [ ] Test şəkili ilə `/classify` test et
- [ ] Flutter app-ını çalıştır
- [ ] "📷 Bitki Təhlili" səhifəsində şəkil seç
- [ ] Model prediction nəticəsini yoxla

---

## 🎯 Sonrakı Addımlar

1. **TFLite Model Konversiyası**: Mobil dəstəyi üçün `.tflite` formatına çevir
2. **iOS/Android Build**: Native platformlara model ekle
3. **Model Optimization**: Quantization ilə modeli sıxlaşdır
4. **CI/CD Pipeline**: Otomatik testing və deployment
5. **Model Versioning**: Yeni model versiyaları idarə et

---

**Son Yeniləmə**: 2025-12-18  
**Versiya**: 1.0.0  
**Status**: 🟢 Hazır

