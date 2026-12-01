from pathlib import Path

file_categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".mp3": "Audio",
    ".mp4": "Videos"
}

def scan_folder(path_name):
    folder = Path(path_name)
    new_data = folder.exists()
    if new_data  and folder.is_dir() :
        v1 = folder.resolve()
        print("your folder is valid ")
        return v1
    else:
        return "invalid folder"    
    
def list_folder_contents(path_name):
    folder = Path(path_name)
    folder_exists = folder.exists()
    folder_is_dir = folder.is_dir()
    if folder_exists:
        print("folder is exists")
        v1 = folder.resolve()
        if folder_is_dir:
            print(f"the folder is {v1}")
            for item in folder.iterdir():
                print(f"name:{item.name}")    
                print(f"file_extension:{item.suffixes}")
                print(f"the item {item.stat().st_size}bytes")
                print(f"the item {item.stat().st_size/1024}kb")
                print(f"the file category {file_categories.get(item.suffix,'others')}")
                if item.is_file():
                    print("it is file")
                else:
                    print("it is dir")    
                print("\n")
        else:
            print("the given path is not a directory")                 
    else:
        return "invalid folder"