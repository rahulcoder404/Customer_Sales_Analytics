
import requests
import zipfile
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
DATA_DIR = BASE_DIR / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# UCI Dataset Download URL
url = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"

zip_path = DATA_DIR / "online_retail_ii.zip"

print("Downloading dataset...")

response = requests.get(url, timeout=120)
response.raise_for_status()

with open(zip_path, "wb") as file:
    file.write(response.content)

print("Download completed!")

# Extract ZIP file
print("Extracting dataset...")

with zipfile.ZipFile(zip_path, "r") as zip_file:
    zip_file.extractall(DATA_DIR)

print("Extraction completed!")

print("Dataset saved at:", DATA_DIR)