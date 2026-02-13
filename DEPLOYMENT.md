# Deployment Guide 🚀

This guide explains how to deploy your Plant Disease Recognition App to various cloud platforms.

## 1. Streamlit Community Cloud (Recommended & Easiest)
Streamlit Cloud is free and specifically designed for Streamlit apps.

### Steps:
1. **Push your code to GitHub**:
   - Create a new repository on GitHub.
   - Upload all project files (`app.py`, `requirements.txt`, `utils.py`, `Procfile`, `model.h5` if small enough).
   - *Note: GitHub has a file size limit of 100MB. If your model is larger, use Git LFS or download it from external storage during runtime.*

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io/).
   - Click "New App".
   - Select your GitHub repository, branch, and main file (`app.py`).
   - Click "Deploy".

3. **Done!** Your app will be live in minutes.

---

## 2. Render

Render is a unified cloud to build and run all your apps and websites.

### Steps:
1. Push your code to GitHub.
2. Sign up at [render.com](https://render.com/).
3. Click "New +" and select **Web Service**.
4. Connect your GitHub repository.
5. Configure the service:
   - **Name**: `plant-disease-app`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
6. Click "Create Web Service".

---

## 3. Railway

Railway is an infrastructure platform where you can provision infrastructure, develop with that infrastructure locally, and then deploy to the cloud.

### Steps:
1. Push your code to GitHub.
2. Sign up at [railway.app](https://railway.app/).
3. Click "New Project" -> "Deploy from GitHub repo".
4. Select your repository.
5. Railway will automatically detect the `Procfile` and deploy your app.
   - Ensure your `Procfile` contains: `web: streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

---

## 4. Heroku

Heroku is a container-based cloud Platform as a Service (PaaS).

### Steps:
1. Install Heroku CLI and login: `heroku login`.
2. Create a new app: `heroku create plant-disease-app`.
3. Add files and commit:
   ```bash
   git add .
   git commit -m "Initial commit"
   ```
4. Push to Heroku: `git push heroku master`.
5. Ensure the app is running: `heroku ps:scale web=1`.
6. Open the app: `heroku open`.

---

## ⚠️ Important Note on Large Files
Deep Learning models (`.h5` files) can be large.
- If your model is >100MB, you cannot push it directly to GitHub.
- **Solution**: Upload the model to Google Drive or AWS S3, and add code in `app.py` to download it automatically if it's missing locally.
