"""
Configuration settings for Spectra
"""
import os

# File upload settings
MAX_FILE_SIZE_MB = 100
ALLOWED_EXTENSIONS = ["mp3", "wav"]
MAX_FILES_PER_BATCH = 10

# Processing settings
DEFAULT_MODEL = "htdemucs"
DEFAULT_FORMAT = "wav"
DEFAULT_SHIFTS = 0
DEFAULT_OVERLAP = 0.25

# Directory settings
UPLOAD_DIR = "./temp_uploads"
OUTPUT_DIR = "./separated_tracks"

# Model descriptions
DEMUCS_MODELS = {
    "htdemucs": "High-Quality Demucs model for general use.",
    "htdemucs_ft": "Fine-tuned version of htdemucs for better separation.",
    "mdx_extra_q": "Extra quality model for more detailed separation."
}

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
