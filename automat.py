import os
import shutil

path = "/Users/daana008/Downloads"

for file_ in os.listdir(path):
    full_path = os.path.join(path, file_)

    if os.path.isdir(full_path):
        continue

    name, ext = os.path.splitext(file_)
    ext = ext[1:]

    if not ext:
        continue

    target = os.path.join(path, ext)
    os.makedirs(target, exist_ok=True)

    shutil.move(full_path, os.path.join(target, file_))
