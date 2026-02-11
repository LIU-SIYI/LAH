
import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

from app.services.local_translator import LocalTranslator

if __name__ == "__main__":
    print("Pre-downloading translation model...")
    try:
        LocalTranslator.load_model()
        print("Model download complete.")
    except Exception as e:
        print(f"Error downloading model: {e}")
