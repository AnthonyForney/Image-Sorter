import os
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import torch
import clip
import shutil

device = 'cuda' if torch.cuda.is_available() else 'cpu'
model, preprocess = clip.load('ViT-B/32', device=device)
model.eval()

new_folder_path = "image_sorter/resized_photos"
old_folder_path = "image_sorter/old_photos"
output = "image_sorter/sorted_photos"

os.makedirs(output, exist_ok=True)

def photo_sorter(folder):
    features = []
    filenames = []

    for filename in os.listdir(new_folder_path):
        file_path = os.path.join(new_folder_path, filename)

        if filename.lower().endswith(('.jpg', '.jpeg')):
            
            with Image.open(file_path) as img:
                img = img.convert("RGB")
                tensor = preprocess(img).unsqueeze(0).to(device)
                
                with torch.no_grad():
                    feature = model.encode_image(tensor)
                    feature /= feature.norm(dim=-1, keepdim=True)

                features.append(feature)
                filenames.append(filename)
    

        else:
            print(f"skipped file. Not image: {filename}")
    
    features = torch.cat([f.cpu() for f in features])
    
    num_clusters = 7
   
    kmeans = KMeans(n_clusters=num_clusters, random_state=42)
    labels = kmeans.fit_predict(features.numpy())


    for i, filename in enumerate(filenames):    
        cluster_folder = os.path.join(output, f"Collection_{labels[i]}")
        os.makedirs(cluster_folder, exist_ok=True)
        shutil.copy(os.path.join(old_folder_path, filename), cluster_folder)

    print("===== SORT COMPLETE! =====")

photo_sorter(new_folder_path)
    