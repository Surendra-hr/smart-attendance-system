from facenet_pytorch import InceptionResnetV1
import torch
import cv2

# Load pretrained FaceNet model
model = InceptionResnetV1(pretrained='vggface2').eval()

def get_embedding(face_img):
    face_img = cv2.resize(face_img, (160, 160))
    face_img = torch.tensor(face_img).permute(2,0,1).float().unsqueeze(0)
    
    embedding = model(face_img)
    return embedding.detach().numpy()