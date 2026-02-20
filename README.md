# Plant Disease Recognition Web App 🌿

## 1️⃣ Project Overviews

### Problem Statement
Plant diseases are a major threat to food security, causing significant production losses. Early and accurate diagnosis is crucial for effective disease management. However, manual identification by experts is time-consuming, expensive, and not always accessible to farmers in remote areas.

### Objectives
- Develop an automated system to detect plant diseases from leaf images.
- Utilize Deep Learning (CNNs/Transfer Learning) for high accuracy.
- Provide a user-friendly web interface for easy access.
- Offer actionable advice (disease name, confidence score, treatment suggestions).

### Tech Stack
- **Language**: Python 3.8+ (Note: TensorFlow is currently incompatible with Python 3.12+. Please use Python 3.9 - 3.11 for model training).
- **Deep Learning**: TensorFlow/Keras (MobileNetV2 for Transfer Learning)
- **Web Framework**: Streamlit (fast, interactive, data-centric)
- **Frontend**: Streamlit Components (HTML/CSS abstraction)
- **Deployment**: Streamlit Cloud / Render / Railway

---

## ⚠️ Important Compatibility Note
**TensorFlow does not yet support Python 3.12+ (including 3.14).**
- If you run this app on Python 3.14, it will automatically enter **Demo Mode**.
- In Demo Mode, the app simulates predictions so you can verify the UI and logic.
- To train the model and get real predictions, please install Python 3.10 or 3.11.

---

## 2️⃣ Dataset

The project uses the **PlantVillage Dataset**, which contains over 50,000 images of healthy and diseased plant leaves across 38 classes.

### How to Get the Dataset
1. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease).
2. Extract the `PlantVillage` folder.
3. Place it inside a folder named `dataset` in the project root:
   ```
   /Plant
     /dataset
       /PlantVillage
         /Potato___Early_blight
         /Potato___Late_blight
         /Potato___healthy
         ... (other classes)
   ```

### Data Preprocessing
- **Resizing**: Images are resized to 224x224 pixels (standard for MobileNetV2).
- **Normalization**: Pixel values are scaled to [0, 1] or [-1, 1].
- **Augmentation**: Random rotations, flips, and zooms to prevent overfitting.
- **Split**: 80% Training, 20% Validation.

---

## 3️⃣ Evaluation Metrics
The model is evaluated based on:
- **Accuracy**: Overall correctness of the model.
- **Precision**: Accuracy of positive predictions.
- **Recall**: Ability to find all positive instances.
- **F1-Score**: Harmonic mean of Precision and Recall.

---

## 4️⃣ How to Run Locally

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the Model** (Skip this if you have the `.h5` file):
   ```bash
   python train.py
   ```
   *Note: This may take time depending on your hardware (GPU recommended).*

3. **Run the Web App**:
   ```bash
   streamlit run app.py
   ```

---

## 5️⃣ Structure
```
/Plant
├── app.py              # Main Streamlit Web Application
├── train.py            # Deep Learning Model Training Script
├── utils.py            # Helper functions (Treatment info, Class names)
├── requirements.txt    # Project Dependencies
├── plant_disease_model.h5  # Trained Model (Generated after training)
└── README.md           # Project Documentation
```
