from ultralytics import YOLO
import os

images_dir = "onSite_images/"
labels_dir = "autoLabels"
os.makedirs(labels_dir, exist_ok=True)
model = YOLO("yolo11n.pt")  # Load your trained YOLO model
class_names = set()
for fname in os.listdir(images_dir):
    if fname.endswith((".jpg", ".png")):
        img_path = os.path.join(images_dir, fname)
        result = model(img_path)[0]  # Single image inference
        
        label_path = os.path.join(labels_dir, fname.rsplit('.', 1)[0] + ".txt")
        with open(label_path, "w") as f:
            for box in result.boxes:
                cls = int(box.cls)
                xc, yc, w, h = box.xywhn[0].tolist()  # Normalized x_center, y_center, width, height
                f.write(f"{cls} {xc} {yc} {w} {h}\n")
                class_names.add(cls)

# Write a separate class mapping file for human reference and training
with open("classes.txt", "w") as classfile:
    for cls in sorted(class_names):
        classfile.write(f"{cls} {model.names[cls]}\n")
