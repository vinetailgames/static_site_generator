import os
import shutil

# A recursive function that copies all the contents from a source directiory to a destination directory
def copy_directory(source_dir, dest_dir):
    # delete all the contents of destination directory
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)
    # copy the source directory to the destination directory
    # We don't use shutil.copytree() because we do it the hard way
    os.mkdir(dest_dir)
    for item in os.listdir(source_dir):
        source_item = os.path.join(source_dir, item)
        dest_item = os.path.join(dest_dir, item)
        if os.path.isfile(source_item):
            shutil.copy(source_item, dest_item)
        else:
            copy_directory(source_item, dest_item)