# How to Enable Real Plant Disease Recognition (Install Python 3.10) 🐍

The current **Python 3.14** you are running is too new for TensorFlow.
Follow these steps to install **Python 3.10** alongside it and enable the real AI model.

## 1️⃣ Download Python 3.10
1. Go to the [Python 3.10.11 Downloads](https://www.python.org/downloads/release/python-31011/) page.
2. Scroll to the **Files** section at the bottom.
3. Download the **Windows installer (64-bit)**.
4. Run the installer.
   - ⚠️ **CRITICAL STEP**: Check the box **"Add Python 3.10 to PATH"** before clicking Install.
   - Keep note of where it installs (usually `C:\Users\YourName\AppData\Local\Programs\Python\Python310`).

## 2️⃣ Create a Virtual Environment for This Project
Open your Command Prompt (cmd) or Terminal in this project folder (`Desktop\Plant`) and run:

```bash
# Verify Python 3.10 is installed
py -3.10 --version

# Create a virtual environment named 'venv' using Python 3.10
py -3.10 -m venv venv
```

## 3️⃣ Activate the Environment
You must activate this environment whenever you work on the project.

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
.\venv\Scripts\Activate
```
*(You will see `(venv)` appear at the start of your command line)*

## 4️⃣ Install Dependencies with TensorFlow
Now that you are in the correct Python environment:

1. **Open `requirements.txt`** and **uncomment** `tensorflow`:
   ```text
   streamlit
   tensorflow  <-- Remove the '#' symbol
   pillow
   numpy
   matplotlib
   ```

2. **Install the libraries**:
   ```bash
   pip install -r requirements.txt
   ```

## 5️⃣ Train the Model
Now proper AI training will work!

1. Make sure you have the **PlantVillage dataset** in the `dataset/` folder (see README.md).
2. Run the training script:
   ```bash
   python train.py
   ```
   *(This will create the `plant_disease_model.h5` file)*

## 6️⃣ Run the App
```bash
streamlit run app.py
```
🎉 The app will now use the **Real AI Model** instead of Demo Mode!
