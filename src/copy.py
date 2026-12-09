import os
import shutil

def copy(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)

    for name in os.listdir(source):
        source_path= os.path.join(source,name)
        destination_path= os.path.join(destination,name)

        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
            print(f"copied{name}")
        else:
            print("not a file but a directory")
            copy(source_path,destination_path)
