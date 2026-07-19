import os
import time
import uuid
from config import TEMP_DIR, TEMP_FILE_MAX_AGE_SECONDS

# saving temp files, generating unique names, and cleaning up old ones

def save_temp_file(file_bytes: bytes, suffix: str = ".pdf") -> str:
    # Every saved file gets a random uuid name so concurrent users never collide
    filename = f"{uuid.uuid4().hex}{suffix}"
    filepath = os.path.join(TEMP_DIR, filename)
    with open(filepath, "wb") as f:
        f.write(file_bytes)
    return filepath


def new_output_path(suffix: str = ".pdf") -> str:
    # Generates a fresh path for a service function to write its result to
    filename = f"{uuid.uuid4().hex}{suffix}"
    return os.path.join(TEMP_DIR, filename)


def cleanup_old_temp_files() -> int:
    # Deletes any temp file older than TEMP_FILE_MAX_AGE_SECONDS
    # Call this periodically (e.g. on each request, or a background loop)
    now = time.time()
    removed = 0
    for name in os.listdir(TEMP_DIR):
        path = os.path.join(TEMP_DIR, name)
        if os.path.isfile(path) and (now - os.path.getmtime(path)) > TEMP_FILE_MAX_AGE_SECONDS:
            os.remove(path)
            removed += 1
    return removed