import os
import urllib.request

MODEL_URL = "https://huggingface.co/mathenthusiast/render-deploy/resolve/main/cs.pkl"
MODEL_PATH = "cs.pkl"

if not os.path.exists(MODEL_PATH):
    print("Downloading model... (first time only)")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)