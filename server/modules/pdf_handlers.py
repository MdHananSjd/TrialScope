import os
import shutill #python package to automate file and directory management
from fastapi import UploadFile
import tempfile

UPLOAD_DIR =  "./uploaded_docs"

def save_uploaded_files(files:list(UploadFile))-> list[str]:
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path=[]
    for file in file_path:
        temp_path = os.join(UPLOAD_DIR, file.filename)
        with open(temp_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        file_path.append(temp_path)
    return file_path