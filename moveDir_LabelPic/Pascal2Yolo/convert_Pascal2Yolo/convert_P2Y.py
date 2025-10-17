import os
import xml.etree.ElementTree as ET

# Edit this list with your dataset's class names
classes = ["hat", "person"]

xml_dir = "Pascal2Yolo\pascal_converted\Annotations"     # Directory containing your XML files
yolo_dir = "dataset\labels\total"     # Output directory for YOLO TXT files
os.makedirs(yolo_dir, exist_ok=True)

def convertFormat(size, box):
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]
    x = (box[0] + box[2]) / 2.0
    y = (box[1] + box[3]) / 2.0
    w = box[2] - box[0]
    h = box[3] - box[1]
    return (x * dw, y * dh, w * dw, h * dh)

for filename in os.listdir(xml_dir):
    if not filename.endswith('.xml'):
        continue
    xml_path = os.path.join(xml_dir, filename)
    tree = ET.parse(xml_path)
    root = tree.getroot()
    size = root.find('size')
    w = int(size.find('width').text)
    h = int(size.find('height').text)

    yolo_lines = []
    for obj in root.findall('object'):
        cls = obj.find('name').text
        if cls not in classes:
            continue
        cls_id = classes.index(cls)
        xmlbox = obj.find('bndbox')
        b = (
            float(xmlbox.find('xmin').text),
            float(xmlbox.find('ymin').text),
            float(xmlbox.find('xmax').text),
            float(xmlbox.find('ymax').text)
        )
        yolo_box = convertFormat((w, h), b)
        yolo_lines.append(f"{cls_id} {yolo_box[0]:.6f} {yolo_box[1]:.6f} {yolo_box[2]:.6f} {yolo_box[3]:.6f}")

    image_id = os.path.splitext(filename)[0]
    with open(os.path.join(yolo_dir, f"{image_id}.txt"), "w") as out_file:
        out_file.write("\n".join(yolo_lines))
