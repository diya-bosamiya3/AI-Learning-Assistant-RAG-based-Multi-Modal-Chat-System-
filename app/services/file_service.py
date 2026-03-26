import os

UPLOAD_DIR = "data/uploaded_files"

def save_uploaded_files(uploaded_files):
    file_paths = []

    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

    for file in uploaded_files:
        # Handle both Streamlit & FastAPI
        file_name = getattr(file, "filename", None) or getattr(file, "name", None)

        file_path = os.path.join(UPLOAD_DIR, file_name)

        with open(file_path, "wb") as f:
            f.write(file.file.read() if hasattr(file, "file") else file.getbuffer())

        file_paths.append(file_path)

    return file_paths