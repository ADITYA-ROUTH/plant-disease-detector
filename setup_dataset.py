import os
import zipfile
import shutil

# Configuration
ZIP_FILE_NAME = "archive.zip" # Default name from Kaggle
DATASET_DIR = "dataset"
TARGET_FOLDER = "PlantVillage"

def main():
    # 1. Check if zip file exists
    zip_path = os.path.join(os.getcwd(), ZIP_FILE_NAME)
    if not os.path.exists(zip_path):
        # Check for other common names helpfully
        files = [f for f in os.listdir('.') if f.endswith('.zip')]
        if len(files) == 1:
            zip_path = os.path.join(os.getcwd(), files[0])
            print(f"ℹ️  Found '{files[0]}', using that.")
        else:
            print(f"❌ Error: Could not find '{ZIP_FILE_NAME}' (or any single .zip file) in this folder.")
            print("   Please download the dataset from Kaggle and move the zip file here.")
            return

    # 2. Create dataset directory
    if not os.path.exists(DATASET_DIR):
        os.makedirs(DATASET_DIR)
        print(f"✅ Created folder: {DATASET_DIR}")

    # 3. Extract
    print(f"⏳ Extracting {os.path.basename(zip_path)}... This may take a minute.")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(DATASET_DIR)
        print("✅ Extraction complete.")
    except zipfile.BadZipFile:
        print("❌ Error: The zip file appears to be corrupted.")
        return

    # 4. Organize (Fix Kaggle's nested structure if needed)
    # Kaggle zips often extract as: dataset/PlantVillage/PlantVillage/...
    # We want: dataset/PlantVillage
    
    base_extract_path = os.path.join(DATASET_DIR, TARGET_FOLDER)
    
    # Check if we have dataset/PlantVillage/PlantVillage
    nested_path = os.path.join(base_extract_path, TARGET_FOLDER)
    if os.path.exists(nested_path):
        print("ℹ️  Fixing nested folder structure...")
        # Move contents up
        for item in os.listdir(nested_path):
            s = os.path.join(nested_path, item)
            d = os.path.join(base_extract_path, item)
            if os.path.exists(d): shutil.rmtree(d) # Remove existing to overwrite
            shutil.move(s, d)
        os.rmdir(nested_path)
        print("✅ Fixed structure.")

    print("\n🎉 Dataset setup complete!")
    print(f"   Images are located in: {os.path.abspath(base_extract_path)}")
    print("\n🚀 You can now run the training command:")
    print("   venv\\Scripts\\python train.py")

if __name__ == "__main__":
    main()
