import json
import os

class_map = {'helmet': 0, 'vest': 1}

for split in ["test", "train", "valid"]:
    ann_dir = f'safety-helmet-and-reflective-jacket-DatasetNinja/{split}/ann'
    label_dir = 'label_folder'
    os.makedirs(label_dir, exist_ok=True)  # Ensure output directory exists
    for fname in os.listdir(ann_dir):
        if not fname.endswith('.json') or fname.startswith("meta"):
            continue
        json_path = os.path.join(ann_dir, fname)
        with open(json_path) as f:
            data = json.load(f)

        width = data["size"]["width"]
        height = data["size"]["height"]

        lines = []
        for obj in data["objects"]:
            if obj["classTitle"] not in class_map:
                continue   # skip unknown classes
            class_id = class_map[obj["classTitle"]]
            (x1, y1), (x2, y2) = obj["points"]["exterior"]
            x_c = ((x1 + x2) / 2) / width
            y_c = ((y1 + y2) / 2) / height
            w = abs(x2 - x1) / width
            h = abs(y2 - y1) / height
            lines.append(f"{class_id} {x_c:.6f} {y_c:.6f} {w:.6f} {h:.6f}")

        base = os.path.splitext(fname)[0]
        txt_path = os.path.join(label_dir, base + '.txt')
        with open(txt_path, 'w') as out:
            out.write('\n'.join(lines) + '\n')
