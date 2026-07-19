import os

# Base directory for this backend (folder this file lives in)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Where uploaded and processed files live temporarily
TEMP_DIR = os.path.join(BASE_DIR, "temp")

# Max upload size per file (25 MB) - keeps the server from choking on huge files
MAX_FILE_SIZE_MB = 25
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

# Only these extensions are accepted for PDF-input tools
ALLOWED_PDF_EXTENSIONS = {".pdf"}

# How long (in seconds) a temp file is allowed to live before cleanup removes it
TEMP_FILE_MAX_AGE_SECONDS = 15 * 60  # 15 minutes

# Make sure the temp folder actually exists on startup
os.makedirs(TEMP_DIR, exist_ok=True)