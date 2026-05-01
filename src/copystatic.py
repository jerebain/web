import os
import shutil

def copy_static(source, destination):
    if os.path.exists(destination) is True:
        shutil.rmtree(destination)
        os.mkdir(destination)
    else:
        os.mkdir(destination)
    contents = os.listdir(path=source)
    for c in contents:
        content = os.path.join(source, c)
        if os.path.isfile(content) is True:
            shutil.copy(content, destination)
        else:
            des_dir = os.path.join(destination, c)
            copy_static(content, des_dir)
        