import os
import shutil

def organize_folder(path='.'):
    for file in os.listdir(path):
        if os.path.isfile(os.path.join(path, file)):
            ext = file.split('.')[-1].lower()
            folder = os.path.join(path, ext.upper())
            os.makedirs(folder, exist_ok=True)
            shutil.move(os.path.join(path, file), os.path.join(folder, file))


