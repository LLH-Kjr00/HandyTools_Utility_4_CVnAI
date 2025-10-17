import os
from moveDir_LabelPic import moveFiles_LabelPic_total
from dirFiles_Util import move_files, check_subfolder_exists, check_subfolder_existsThenmake, get_all_files, shuffle_and_slice

def moveFiles_LabelPic_resort(imagesFolder, labelsFolder):
    # Get files from train/val for images and labels
    imageFiles = get_all_files(os.path.join(imagesFolder, "train")) + get_all_files(os.path.join(imagesFolder, "val"))
    labelFiles = get_all_files(os.path.join(labelsFolder, "train")) + get_all_files(os.path.join(labelsFolder, "val"))

    # Setup splits and targets
    has_test_images = check_subfolder_exists('dataset/images/', 'test')
    has_test_labels = check_subfolder_exists('dataset/labels/', 'test')
    if has_test_images and has_test_labels:
        ratio = [7, 2, 1]
        target_dirs = ['train', 'test', 'val']
    else:
        ratio = [7, 3]
        target_dirs = ['train', 'val']

    # Ensure subfolders exist
    for split in target_dirs:
        check_subfolder_existsThenmake('dataset/images/', split)
        check_subfolder_existsThenmake('dataset/labels/', split)

    # Shuffle and slice
    images_sliced, labels_sliced = shuffle_and_slice(imageFiles, labelFiles, ratio)
    for target, img_slice, lab_slice in zip(target_dirs, images_sliced, labels_sliced):
        move_files(img_slice, os.path.join('dataset/images', target))
        move_files(lab_slice, os.path.join('dataset/labels', target))

def main():
    imagesFolder = "dataset/images"
    labelsFolder = "dataset/labels"
    total_images_exist = len(get_all_files(os.path.join(imagesFolder, "total"))) > 0
    total_labels_exist = len(get_all_files(os.path.join(labelsFolder, "total"))) > 0
    print(total_labels_exist)
    if total_images_exist or total_labels_exist:
        moveFiles_LabelPic_total()
    else:
        moveFiles_LabelPic_resort(imagesFolder, labelsFolder)

if __name__ == "__main__":
    main()
