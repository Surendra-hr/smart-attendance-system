import os
import cv2
import pickle
import numpy as np
from models.facenet import get_embedding

EMBEDDINGS_DIR = "embeddings"

# ensure folder exists
os.makedirs(EMBEDDINGS_DIR, exist_ok=True)

known_faces = {}

for file in os.listdir(EMBEDDINGS_DIR):
    if file.endswith(".jpg"):
        path = os.path.join(EMBEDDINGS_DIR, file)
        name = os.path.splitext(file)[0]

        img = cv2.imread(path)

        if img is None:
            print(f"❌ Could not read {file}")
            continue

        embedding = get_embedding(img)

        if embedding is None or embedding.size == 0:
            print(f"❌ Skipping {file}")
            continue

        embedding = embedding.flatten()

        if embedding.shape[0] != 512:
            print(f"❌ Wrong shape for {file}")
            continue

        known_faces[name] = embedding

# SAVE FILE (CREATE NEW)
with open("embeddings/known_faces.pkl", "wb") as f:
    pickle.dump(known_faces, f)

print("✅ Embeddings file created successfully!")