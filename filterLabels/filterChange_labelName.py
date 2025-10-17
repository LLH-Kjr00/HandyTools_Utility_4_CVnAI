import os

label_root = "label_folder"

for dirpath, dirnames, filenames in os.walk(label_root):
    for fname in filenames:
        if fname.endswith(".txt"):
            fpath = os.path.join(dirpath, fname)
            with open(fpath) as f:
                #lines = [("2" + l[1:]) if l.startswith("4 ") else
                 #        ("1" + l[1:]) if l.startswith("5 ") else
                 #        l if l.startswith(("0 ", "1 ", "2 ")) else
                 #        ""  # Erase any other line
                 #        for l in f.readlines()]
                 lines = [("0" + l[1:]) if l.startswith("1 ") else
                        ("1" + l[1:]) if l.startswith("0 ") else
                        l if l.startswith("2 ") else

                         ""  # Erase any other line
                         for l in f.readlines()]
            # Remove any empty strings (erased lines)
            lines = [l for l in lines if l.strip() != ""]
            with open(fpath, "w") as f:
                f.writelines(lines)
