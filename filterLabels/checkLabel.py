import cv2
import matplotlib.pyplot as plt



def draw_yolo_labels(image_path, label_path, class_names=None, box_color=(0, 255, 0), thickness=2):
    # Load image
    image = cv2.imread(image_path)
    h, w = image.shape[:2]

    # Read annotation file
    with open(label_path, 'r') as f:
        labels = f.readlines()

    for line in labels:
        fields = line.strip().split()
        if len(fields) != 5:
            continue  # skip invalid lines
        class_id, x_center, y_center, bw, bh = map(float, fields)
        # Convert normalized to absolute pixel values
        x_center, y_center, bw, bh = x_center * w, y_center * h, bw * w, bh * h
        xmin = int(x_center - bw / 2)
        ymin = int(y_center - bh / 2)
        xmax = int(x_center + bw / 2)
        ymax = int(y_center + bh / 2)
        # Draw bounding box
        # Draw class label if names are provided
        if class_names:
            label_text = class_names[int(class_id)]
            cv2.rectangle(image, (xmin, ymin), (xmax, ymax), (0+ 25*int(class_id), 255 - 25*int(class_id), 0), thickness)

        else:
            label_text = f'class {int(class_id)}'
        cv2.putText(image, label_text, (xmin, ymin - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

    # Display the image with matplotlib (RGB channel order)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.show()

# Example usage
# Put your class names here, or leave as None
image = "helmet-person-vest.v12i.yolov11/train/images/000145_jpg.rf.99c8df6a9837ca64b29e4aed184f59b9.jpg"
label = "helmet-person-vest.v12i.yolov11/train/labels/000145_jpg.rf.99c8df6a9837ca64b29e4aed184f59b9.txt"
class_names = ['class0', 'class1', 'class2', 'class3','class4', 'class5', 'class6','class7','class8','class9']  # <-- replace with your actual classes
draw_yolo_labels(image, label, class_names)