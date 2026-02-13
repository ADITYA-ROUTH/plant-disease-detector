import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
import json
import os
import time
import datetime
import plotly.express as px
import pandas as pd
from utils import get_treatment_info, get_all_classes, create_pdf_report

# --- Page Config ---
st.set_page_config(page_title="Plant Disease Recognition System", page_icon="🌿", layout="wide")

# --- Configuration ---
MODEL_PATH = 'plant_disease_model.h5'
CLASS_INDICES_PATH = 'class_indices.json'
IMG_SIZE = (224, 224)
HISTORY_FILE = 'history.json'

# --- Custom CSS ---
st.markdown("""
    <style>
    .result-box {
        padding: 20px;
        border-radius: 12px;
        background-color: #f0f2f6;
        border-left: 5px solid #2E8B57;
        margin-bottom: 20px;
        color: #000000; /* Force black text for visibility */
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Helper Functions ---
@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    try:
        return tf.keras.models.load_model(MODEL_PATH)
    except Exception as e:
        return None

def load_class_indices():
    if os.path.exists(CLASS_INDICES_PATH):
        with open(CLASS_INDICES_PATH, 'r') as f:
            return json.load(f)
    return {}

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_history_entry(class_name, confidence, description, treatment):
    history = load_history()
    entry = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "diagnosis": class_name,
        "confidence": float(confidence),
        "description": description,
        "treatment": treatment
    }
    history.insert(0, entry)
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f)

def delete_history_entry(index):
    history = load_history()
    if 0 <= index < len(history):
        del history[index]
        with open(HISTORY_FILE, 'w') as f:
            json.dump(history, f)

def predict_image(image, model, class_indices):
    if model is None:
        # Demo/Fallback Mode
        time.sleep(1)
        all_classes = get_all_classes()
        predicted_class_name = "Demo_Disease"
        confidence = 0.95
        all_probs = np.zeros(len(all_classes))
        idx_to_class = {i: name for i, name in enumerate(all_classes)}
        return predicted_class_name, confidence, all_probs, idx_to_class

    image = image.resize(IMG_SIZE)
    img_array = tf.keras.preprocessing.image.img_to_array(image)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0
    
    # Preprocess input (scales to [-1, 1], required for MobileNetV2)
    # img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
    
    predictions = model.predict(img_array)
    predicted_class_idx = np.argmax(predictions[0])
    confidence = np.max(predictions[0])
    
    idx_to_class = {v: k for k, v in class_indices.items()}
    predicted_class_name = idx_to_class.get(predicted_class_idx, "Unknown")
    
    return predicted_class_name, confidence, predictions[0], idx_to_class

# --- Main App ---
def main():
    # --- Sidebar & Settings ---
    st.sidebar.title("🌿 Plant Disease Recognition System")
    
    # Language Selection (UI Text Dictionary)
    lang = st.sidebar.selectbox("Language / भाषा / Idioma", ["English", "Hindi", "Spanish"])
    
    translations = {
        "English": {"title": "Plant Doctor AI", "upload": "Upload Image", "analyze": "Analyze Image", "result": "Diagnosis Result"},
        "Hindi": {"title": "पौधा चिकित्सक AI", "upload": "तस्वीर अपलोड करें", "analyze": "विश्लेषण करें", "result": "निदान परिणाम"},
        "Spanish": {"title": "Doctor de Plantas IA", "upload": "Subir Imagen", "analyze": "Analizar Imagen", "result": "Resultado del Diagnóstico"}
    }
    texts = translations.get(lang, translations["English"])

    # Navigation
    app_mode = st.sidebar.radio("Navigation", ["Home", "Disease Recognition", "Dashboard", "History"])

    # --- Home Page ---
    if app_mode == "Home":
        st.title("🌿 Plant Disease Recognition System")
        st.image("https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80", use_container_width=True)
        st.markdown("""
        ### Welcome to the Plant Disease Recognition System!
        We help you identify plant diseases efficiently using Deep Learning.
        
        #### 🌟 Features:
        - **Instant Disease Detection**: Upload a photo and get results in seconds.
        - **Smart Reports**: Download detailed PDF reports for your records.
        - **Multilingual Support**: Use the app in English, Hindi, or Spanish.
        """)

    # --- Disease Recognition Page ---
    elif app_mode == "Disease Recognition":
        st.title(f"🔍 {texts['analyze']}")
        
        model = load_model()
        class_indices = load_class_indices()
        
        tab1, tab2 = st.tabs(["📸 Phone Camera / Upload", "🔴 Live Webcam"])
        image_file = None
        
        with tab1:
            st.info("📱 **Mobile Users:** Tap 'Browse files' -> Select 'Camera' to use your **Back Camera**.")
            image_file = st.file_uploader(texts['upload'], type=['jpg', 'png', 'jpeg'])
        with tab2:
            st.caption("Instructions: If this opens the selfie camera, try the 'Phone Camera' tab instead.")
            camera_img = st.camera_input("Take a Photo")
            if camera_img: image_file = camera_img
            
        if image_file:
            image = Image.open(image_file)
            st.image(image, caption="Uploaded Image", width=300)
            
            if st.button(texts.get('analyze', 'Analyze Image')):
                with st.spinner('Analyzing...'):
                    class_name, confidence, all_probs, idx_to_class = predict_image(image, model, class_indices)

                    if confidence < 0.60:
                        st.warning(f"⚠️ **Low Confidence ({confidence*100:.1f}%)**: The model is interpreting this as '{class_name}', but it isn't sure. If this isn't a plant leaf, please ignore this result!")
                    description, treatment = get_treatment_info(class_name)
                    save_history_entry(class_name, confidence, description, treatment)
                    
                    st.session_state['last_result'] = {
                        "class_name": class_name,
                        "confidence": confidence,
                        "description": description,
                        "treatment": treatment,
                        "all_probs": all_probs,
                        "idx_to_class": idx_to_class
                    }
            
            if 'last_result' in st.session_state:
                res = st.session_state['last_result']
                st.success("Analysis Complete!")
                
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown(f'<div class="result-box"><h3>{res["class_name"]}</h3><p>Confidence: {res["confidence"]*100:.1f}%</p></div>', unsafe_allow_html=True)
                    st.markdown(f"**📝 Disease Description:** {res['description']}")
                    st.markdown(f"**💊 Recommended Treatment:** {res['treatment']}")
                    
                    search_query = f"{res['class_name']} treatment fungicide"
                    amazon_url = f"https://www.amazon.com/s?k={search_query.replace(' ', '+')}"
                    st.markdown(f"🛒 **[Buy Medicine/Treatment on Amazon]({amazon_url})**")
                    
                    pdf_bytes = create_pdf_report(res['class_name'], res['confidence'], res['description'], res['treatment'])
                    st.download_button(
                        label="📄 Download PDF Report",
                        data=pdf_bytes,
                        file_name=f"plant_report_{int(time.time())}.pdf",
                        mime="application/pdf"
                    )
                
                with col2:
                    st.caption("Top Predictions:")
                    # Reconstruct top 3 properly
                    all_probs = res['all_probs']
                    idx_to_class = res['idx_to_class']
                    top_3 = np.argsort(all_probs)[-3:][::-1]
                    for idx in top_3:
                        lbl = idx_to_class.get(idx, "Unknown")
                        prob = all_probs[idx]
                        st.write(f"{lbl}: {prob*100:.1f}%")
                        st.progress(float(prob))


    # --- Dashboard Page ---
    elif app_mode == "Dashboard":
        st.title("📊 Personal Benefit Dashboard")
        history = load_history()
        
        if not history:
            st.info("No data yet. Analyze some plants first to see your stats!")
        else:
            df = pd.DataFrame(history)
            
            # Metric Cards
            total_scans = len(df)
            unique_diseases = df['diagnosis'].nunique()
            avg_confidence = df['confidence'].mean() * 100
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Scans", total_scans)
            col2.metric("Unique Issues Detected", unique_diseases)
            col3.metric("Avg. AI Confidence", f"{avg_confidence:.1f}%")
            
            st.divider()
            
            # Charts Layout (Side-by-Side)
            c1, c2 = st.columns(2)
            
            with c1:
                st.subheader("Disease Distribution")
                # Donut chart looks more modern
                fig_pie = px.pie(df, names='diagnosis', hole=0.4)
                st.plotly_chart(fig_pie, use_container_width=True)
                
            with c2:
                st.subheader("Confidence Timeline")
                # Line chart is better for timeline than bar
                fig_line = px.line(df, x='timestamp', y='confidence', markers=True, title='AI Confidence Trend')
                st.plotly_chart(fig_line, use_container_width=True)
            
    # --- History Page ---
    elif app_mode == "History":
        st.title("📜 Analysis History")
        
        if st.sidebar.button("Clear All History"):
             with open(HISTORY_FILE, 'w') as f:
                json.dump([], f)
             st.rerun()

        history = load_history()
        
        if not history:
             st.info("No analysis history found. Go to 'Disease Recognition' to analyze some plants!")
        else:
            for i, entry in enumerate(history):
                with st.expander(f"{entry['timestamp']} - {entry['diagnosis']} ({entry['confidence']*100:.1f}%)"):
                    st.markdown(f"""
                    **Diagnosis:** {entry['diagnosis']}
                    **Confidence:** {entry['confidence']*100:.2f}%
                    
                    **📝 Description:**
                    {entry.get('description', 'No description available.')}
                    
                    **💊 Treatment:**
                    {entry.get('treatment', 'No treatment info available.')}
                    """)
                    
                    if st.button("Delete Entry", key=f"del_{i}"):
                        delete_history_entry(i)
                        st.rerun()
if __name__ == "__main__":
    main()
