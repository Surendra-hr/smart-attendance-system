import numpy as np
import pickle

# Load known faces
with open("embeddings/known_faces.pkl", "rb") as f:
    known_faces = pickle.load(f)

def recognize_face(embedding, threshold=1.5):
    min_dist = float("inf")
    name = "Unknown"

    for person_name, stored_emb in known_faces.items():
        dist = np.linalg.norm(embedding - stored_emb)

        if dist < min_dist:
            min_dist = dist
            name = person_name

    print("Distance:", min_dist)  # DEBUG

    if min_dist > threshold:
        return "Unknown"

    return name