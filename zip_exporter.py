import zipfile
import os

def export_zip(gif_paths: list, zip_path: str):
    with zipfile.ZipFile(zip_path, 'w') as zipf:
        for gif in gif_paths:
            zipf.write(gif, arcname=os.path.basename(gif))