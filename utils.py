import json
import os

def load_class_indices(file_path):
    """
    Load class indices from a JSON file generated during training.
    """
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    return {}




import google.generativeai as genai

def get_gemini_response(api_key, prompt):
    """
    Get response from Google Gemini model.
    """
    try:
        genai.configure(api_key=api_key)
        
        # Use the latest stable model
        model = genai.GenerativeModel('gemini-1.5-flash') 
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        return f"Error: {str(e)}. Please check your API key and ensure it has access to 'gemini-1.5-flash'."

def get_treatment_info(disease_name):
    """
    Get description and treatment for a given disease name.
    """
    project_db = {
        'Apple___Apple_scab': {
            'description': 'Apple scab is caused by the fungus Venturia inaequalis. It causes olive-green to black spots on leaves and fruit.',
            'treatment': 'Apply fungicides such as Captan or Myclobutanil. Prune infected branches to improve air circulation. Clean up fallen leaves.'
        },
        'Apple___Black_rot': {
            'description': 'Black rot is a fungal disease that causes circular brown spots on leaves and firm, black rot on fruit.',
            'treatment': 'Remove and destroy mummified fruit and cankered twigs. Use appropriate fungicides during the growing season.'
        },
        'Apple___Cedar_apple_rust': {
            'description': 'Cedar-apple rust causes bright orange-yellow spots on apple leaves and galls on cedar trees.',
            'treatment': 'Remove nearby red cedar trees if possible. Apply fungicides labeled for rust control (e.g., Immunox).'
        },
        'Apple___healthy': {
            'description': 'The apple leaf appears healthy with no visible signs of disease.',
            'treatment': 'Continue regular care: proper watering, fertilization, and monitoring for pests.'
        },
        'Blueberry___healthy': {
              'description': 'The blueberry leaf appears healthy.',
              'treatment': 'Maintain soil acidity (pH 4.5-5.5) and provide consistent moisture.'
        },
        'Cherry_(including_sour)___Powdery_mildew': {
            'description': 'Powdery mildew appears as a white, powdery growth on leaves and shoots, often causing distortion.',
            'treatment': 'Prune for good airflow. Apply sulfur or potassium bicarbonate-based fungicides.'
        },
        'Cherry_(including_sour)___healthy': {
            'description': 'The cherry leaf is healthy.',
            'treatment': 'Monitor for pests like aphids and scale. Ensure proper irrigation.'
        },
        'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': {
             'description': 'Gray leaf spot creates rectangular, gray-to-tan lesions on corn leaves, limiting photosynthesis.',
             'treatment': 'Plant resistant hybrids. Rotate crops. Apply fungicides if disease pressure is high early in the season.'
        },
        'Corn_(maize)___Common_rust_': {
             'description': 'Common rust produces raised, cinnamon-brown pustules on both leaf surfaces.',
             'treatment': 'Most hybrids have resistance. Fungicides are rarely needed unless the infection is severe and early.'
        },
        'Corn_(maize)___Northern_Leaf_Blight': {
             'description': 'Northern corn leaf blight causes long, elliptical, gray-green lesions on leaves.',
             'treatment': 'Use resistant hybrids. Crop rotation and tillage to bury residue help reduce inoculum.'
        },
        'Corn_(maize)___healthy': {
             'description': 'The corn plant is healthy.',
             'treatment': 'Ensure adequate nitrogen and water during critical growth stages.'
        },
        'Grape___Black_rot': {
             'description': 'Black rot causes small, tan spots on leaves and shriveled, black grapes.',
             'treatment': 'Remove mummified berries. Apply fungicides (e.g., Mancozeb, Myclobutanil) from early spring through mid-summer.'
        },
        'Grape___Esca_(Black_Measles)': {
             'description': 'Esca causes tiger-stripe patterns on leaves and dark spotting on berries.',
             'treatment': 'There is no cure. Prevent by protecting pruning wounds and removing infected vines.'
        },
        'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
             'description': 'Leaf blight causes large, irregular brown spots with dark borders on grape leaves.',
             'treatment': 'Apply fungicides suitable for leaf spot diseases. Remove infected leaves.'
        },
        'Grape___healthy': {
             'description': 'The grape vine is healthy.',
             'treatment': 'Prune annually to maintain structure and airflow. Monitor for pests.'
        },
        'Orange___Haunglongbing_(Citrus_greening)': {
             'description': 'Citrus greening is a bacterial disease spread by psyllids, causing yellowing leaves and misshapen fruit.',
             'treatment': 'There is no cure. Remove infected trees immediately. Control the Asian citrus psyllid vector.'
        },
        'Peach___Bacterial_spot': {
             'description': 'Bacterial spot causes small, water-soaked spots on leaves that turn brown and fall out (shot-hole effect).',
             'treatment': 'Plant resistant varieties. Apply copper sprays during dormancy and early season.'
        },
        'Peach___healthy': {
             'description': 'The peach tree is healthy.',
             'treatment': 'Regular pruning and proper fertilization are key to good fruit production.'
        },
        'Pepper,_bell___Bacterial_spot': {
             'description': 'Bacterial spot causes small, dark, water-soaked spots on leaves and fruit.',
             'treatment': 'Use disease-free seeds. Rotate crops. Apply copper-based bactericides.'
        },
        'Pepper,_bell___healthy': {
             'description': 'The pepper plant is healthy.',
             'treatment': 'Provide consistent water and support heavy fruiting branches.'
        },
        'Potato___Early_blight': {
            'description': 'Early blight causes dark, concentric rings (target-like) on older leaves.',
            'treatment': 'Apply fungicides (Chlorothalonil, Mancozeb). Ensure proper nitrogen and avoid overhead watering.'
        },
        'Potato___Late_blight': {
            'description': 'Late blight is a serious disease causing large, dark, water-soaked spots on leaves and rapid plant decay.',
            'treatment': 'Apply rigorous fungicide schedule (e.g., Metalaxyl). Destroy infected plants immediately to prevent spread.'
        },
        'Potato___healthy': {
            'description': 'The potato plant is healthy.',
            'treatment': 'Hill soil around stems. Monitor for pests like Colorado potato beetle.'
        },
        'Raspberry___healthy': {
            'description': 'The raspberry plant is healthy.',
            'treatment': 'Prune out old canes after fruiting. Mulch to retain moisture.'
        },
        'Soybean___healthy': {
             'description': 'The soybean plant is healthy.',
             'treatment': 'Monitor for pests like aphids and soybean cyst nematodes.'
        },
        'Squash___Powdery_mildew': {
             'description': 'Powdery mildew appears as white, powdery spots on leaves and stems.',
             'treatment': 'Plant resistant varieties. Apply sulfur or potassium bicarbonate. Improve air circulation.'
        },
        'Strawberry___Leaf_scorch': {
             'description': 'Leaf scorch causes irregular purple blotches on leaves that can coalesce.',
             'treatment': 'Remove infected leaves after harvest. Apply fungicides if necessary.'
        },
        'Strawberry___healthy': {
             'description': 'The strawberry plant is healthy.',
             'treatment': 'Mulch with straw to keep fruit clean. Renovate beds after harvest.'
        },
        'Tomato___Bacterial_spot': {
             'description': 'Bacterial spot causes small, dark spots on leaves and fruit.',
             'treatment': 'Use copper sprays. Avoid overhead watering. Remove infected plant debris.'
        },
        'Tomato___Early_blight': {
             'description': 'Early blight causes concentric rings on lower leaves, leading to yellowing and defoliation.',
             'treatment': 'Apply fungicides (Chlorothalonil). Mulch to prevent soil splash. Stake plants.'
        },
        'Tomato___Late_blight': {
             'description': 'Late blight causes large, greasy, gray-green spots on leaves and rapid decay.',
             'treatment': 'Very destructive. Apply specific fungicides (late blight specific). Remove infected plants.'
        },
        'Tomato___Leaf_Mold': {
             'description': 'Leaf mold causes yellow spots on the upper leaf surface and olive-green mold on the underside.',
             'treatment': 'Improve ventilation (especially in greenhouses). Apply fungicides.'
        },
        'Tomato___Septoria_leaf_spot': {
             'description': 'Septoria leaf spot causes numerous small, circular spots with dark borders and light centers.',
             'treatment': 'Remove lower leaves. Apply fungicides. clean up crop debris.'
        },
        'Tomato___Spider_mites Two-spotted_spider_mite': {
             'description': 'Spider mites cause stippling (tiny yellow dots) on leaves and fine webbing.',
             'treatment': 'Use insecticidal soap or horticultural oil. predatory mites can help.'
        },
        'Tomato___Target_Spot': {
             'description': 'Target spot causes dark brown, zonate spots on leaves and fruit.',
             'treatment': 'Apply fungicides. Improve air circulation. Avoid nitrogen excess.'
        },
        'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
             'description': 'TYLCV causes severe stunting, yellowing, and upward curling of leaves.',
             'treatment': 'Control whiteflies (the vector) with insecticides or reflective mulches. Remove infected plants.'
        },
        'Tomato___Tomato_mosaic_virus': {
             'description': 'Mosaic virus causes mottled light and dark green patterns on leaves.',
             'treatment': 'There is no cure. Remove infected plants. Wash hands and tools to prevent spread (very contagious).'
        },
        'Tomato___healthy': {
             'description': 'The tomato plant is healthy.',
             'treatment': 'Support with stakes/cages. Water consistently to prevent blossom end rot.'
        }
    }
    
    info = project_db.get(disease_name)
    
    # Try alternate formatting if direct lookup fails
    if not info:
        # Try with single underscore instead of triple (and vice versa)
        if '___' in disease_name: 
            alt_name = disease_name.replace('___', '_') 
        else: 
            # If input has only single underscores, it's tricky since class names have single underscores too.
            # But PlantVillage usually has Genus___Species_Disease.
            # Let's try to reconstruct it if possible, but simplest is to just check if the input matches any key when replacing underscores.
            pass
            
        # Often the model might return 'Tomato_Late_blight' but key is 'Tomato___Late_blight'
        # Let's iterate keys and find a 'close enough' match if exact fail.
        # This is safer than guessing.
        for key in project_db.keys():
            if key.replace('___', '_') == disease_name or key == disease_name:
                info = project_db[key]
                break

    clean_name = disease_name.replace('___', ' - ').replace('_', ' ')
    
    if info:
        return info['description'], info['treatment']
    else:
        # Fallback for classes not in the manual dictionary or if misspelled
        return f"Identified as {clean_name}.", "Consult a local agricultural extension office for specific treatment in your area."

def get_all_classes():
    """
    Returns a list of all class names that have treatment info defined.
    Useful for demo mode or mapping.
    """
    project_db = {
        'Apple___Apple_scab': {},
        'Apple___Black_rot': {},
        'Apple___Cedar_apple_rust': {},
        'Apple___healthy': {},
        'Blueberry___healthy': {},
        'Cherry_(including_sour)___Powdery_mildew': {},
        'Cherry_(including_sour)___healthy': {},
        'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': {},
        'Corn_(maize)___Common_rust_': {},
        'Corn_(maize)___Northern_Leaf_Blight': {},
        'Corn_(maize)___healthy': {},
        'Grape___Black_rot': {},
        'Grape___Esca_(Black_Measles)': {},
        'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {},
        'Grape___healthy': {},
        'Orange___Haunglongbing_(Citrus_greening)': {},
        'Peach___Bacterial_spot': {},
        'Peach___healthy': {},
        'Pepper,_bell___Bacterial_spot': {},
        'Pepper,_bell___healthy': {},
        'Potato___Early_blight': {},
        'Potato___Late_blight': {},
        'Potato___healthy': {},
        'Raspberry___healthy': {},
        'Soybean___healthy': {},
        'Squash___Powdery_mildew': {},
        'Strawberry___Leaf_scorch': {},
        'Strawberry___healthy': {},
        'Tomato___Bacterial_spot': {},
        'Tomato___Early_blight': {},
        'Tomato___Late_blight': {},
        'Tomato___Leaf_Mold': {},
        'Tomato___Septoria_leaf_spot': {},
        'Tomato___Spider_mites Two-spotted_spider_mite': {},
        'Tomato___Target_Spot': {},
        'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {},
        'Tomato___Tomato_mosaic_virus': {},
        'Tomato___healthy': {}
    }
    return list(project_db.keys())



# --- Enhanced Features ---
from fpdf import FPDF
import datetime

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Plant Doctor AI - Analysis Report', 0, 1, 'C')

def create_pdf_report(diagnosis, confidence, description, treatment):
    """
    Generates a PDF report for the diagnosis.
    Returns bytes.
    """
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Date
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 10, txt=f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align='R')
    pdf.ln(5)
    
    # Diagnosis Section
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, txt=f"Diagnosis: {diagnosis}", ln=True)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, txt=f"Confidence Score: {confidence*100:.2f}%", ln=True)
    pdf.ln(10)
    
    # Description
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, txt="Disease Description:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 6, txt=description) # using multi_cell for wrapping
    pdf.ln(5)
    
    # Treatment
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, txt="Recommended Treatment:", ln=True)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 6, txt=treatment) # using multi_cell for wrapping
    pdf.ln(10)

    # Disclaimer
    pdf.set_font("Arial", 'I', 8)
    pdf.cell(0, 10, txt="This report is generated by AI. Please consult an agricultural expert for confirmation.", ln=True, align='C')
    
    return pdf.output(dest='S').encode('latin-1')

