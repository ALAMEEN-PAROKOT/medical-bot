import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

list_of_files = [
    "src/__init__.py",     # src folder undakkanam, athil __init__.py file undakkanam
    "src/helper.py",       # src/helper.py file
    "src/prompt.py",       # src/prompt.py file
    ".env",                # .env configuration file
    "setup.py",            # setup.py (installation/config)
    "app.py",              # main app file
    "research/trials.ipynb" # research folderil trial notebook
]
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
        logging.info(f"Creating empty file: {filepath}")

    else:
        logging.info(f"{filename} is already exists")