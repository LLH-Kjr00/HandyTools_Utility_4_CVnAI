import os
import shutil
import random

DATASET_DIR = 'dataset'
IMAGE_DIR = os.path.join(DATASET_DIR, 'images')
LABEL_DIR = os.path.join(DATASET_DIR, 'labels')

def get_all_files(directory):
    """Returns a list of all files in the specified directory."""
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

def move_files(source_files, target_dir):
    """Moves files from the source list to the target directory, skipping existing files."""
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    for file in source_files:
        source_file_path = os.path.abspath(file)
        target_file_path = os.path.join(target_dir, os.path.basename(file)).replace('\\', '/')
        if os.path.exists(source_file_path):
            if not os.path.exists(target_file_path):
                try:
                    shutil.move(source_file_path, target_file_path)
                    print(f"Moved: {file} to {target_dir}")
                except Exception as e:
                    print(f"Error moving file {file}: {e}")
            else:
                print(f"Skipped: {file} already exists in {target_dir}")
        else:
            print(f"File not found: {source_file_path}")

def check_subfolder_exists(directory, subfolder):
    """Checks if a subfolder exists within specified directory."""
    return os.path.isdir(os.path.join(directory, subfolder))

def check_subfolder_existsThenmake(directory, subfolder):
    """Creates a subfolder inside directory if it does not exist."""
    pathway = os.path.join(directory, subfolder)
    if not os.path.isdir(pathway):
        os.makedirs(pathway)
        print(f"Created directory: {pathway}")

def shuffle_and_slice(images, labels, ratio):
    """Shuffles images and labels together and splits based on ratio."""
    images.sort()
    labels.sort()
    combined = list(zip(images, labels))
    random.shuffle(combined)
    shuffled_images, shuffled_labels = zip(*combined)
    count = len(shuffled_images)
    slices = [int(count * (r / sum(ratio))) for r in ratio]
    slices[-1] += count - sum(slices)
    indices = [0] + slices[:-1]
    images_sliced = [list(shuffled_images[i : i + s]) for i, s in zip(indices, slices)]
    labels_sliced = [list(shuffled_labels[i : i + s]) for i, s in zip(indices, slices)]
    return images_sliced, labels_sliced
