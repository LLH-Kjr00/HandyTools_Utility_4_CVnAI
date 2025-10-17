import os
from dirFiles_Util import move_files, check_subfolder_exists, check_subfolder_existsThenmake, get_all_files, shuffle_and_slice

def move_converted_labels_to_dataset():
    """Moves converted labels from coco format to dataset/labels/total."""
    source_dir = 'coco_converted/labels/default/'
    target_dir = 'dataset/labels/total'
    converted_labels = get_all_files(source_dir)
    full_paths = [os.path.join(source_dir, f) for f in converted_labels]
    move_files(full_paths, target_dir)

def assign_files_to_subfolders(ratio, target_dirs):
    total_images = get_all_files('dataset/images/total/')
    total_labels = get_all_files('dataset/labels/total/')
    max_count = max(len(total_images), len(total_labels))

    if max_count == 0:
        print(f"Error: No files found for splitting. Images: {len(total_images)}, Labels: {len(total_labels)}")
        return

    # Ensure subfolders exist
    for split in target_dirs:
        check_subfolder_existsThenmake('dataset/images/', split)
        check_subfolder_existsThenmake('dataset/labels/', split)

    # Slice and move files
    images_sliced, labels_sliced = shuffle_and_slice(total_images, total_labels, ratio)
    image_source_dir = 'dataset/images/total'
    label_source_dir = 'dataset/labels/total'
    for target, img_slice, lab_slice in zip(target_dirs, images_sliced, labels_sliced):
        full_img_paths = [os.path.join(image_source_dir, os.path.basename(f)) for f in img_slice]
        full_lab_paths = [os.path.join(label_source_dir, os.path.basename(f)) for f in lab_slice]
        move_files(full_img_paths, os.path.join('dataset/images', target))
        move_files(full_lab_paths, os.path.join('dataset/labels', target))

def moveFiles_LabelPic_total():
    #move_converted_labels_to_dataset()
    has_test_images = check_subfolder_exists('dataset/images/', 'test')
    has_test_labels = check_subfolder_exists('dataset/labels/', 'test')
    if has_test_images and has_test_labels:
        assign_files_to_subfolders([7, 2, 1], ['train', 'test', 'val'])
    else:
        assign_files_to_subfolders([7, 3], ['train', 'val'])
