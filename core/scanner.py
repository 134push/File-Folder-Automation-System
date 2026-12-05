
from pathlib import Path
import hashlib
file_categories = {
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",

    # Documents
    ".pdf": "Documents",
    ".docx": "Documents",
    ".pptx": "Documents",
    ".txt": "Documents",
    ".csv": "Documents",

    # Code & Archives
    ".py": "Code",
    ".json": "Code",
    ".zip": "Archives",
    ".gz": "Archives",
}
file_hash_dic = {}
duplicate = {}

def file_folder_check(path_name):
    folder = Path(path_name)
    return folder.exists() and folder.is_dir()


def file_details(item, indent):
    print(f"\n{indent}==details==")
    print(f"{indent}file : {item.name}")
    print(f"{indent}file_extension : {item.suffix}")
    print(f"{indent}the item : {item.stat().st_size} bytes")

def calculate_file_hash(Path_name):
    sha = hashlib.sha256()
    with open(Path_name,"rb") as file:
        while chunk := file.read(1024 * 1024):
            sha.update(chunk)
    file_hash = sha.hexdigest()
    return file_hash    

def find_duplicate_files(file_hash_dic):
    for item,value in file_hash_dic.items():
        duplicate1 = []
        for item1,value1 in file_hash_dic.items():
            if item == item1 and value == value1:
                continue
            elif value == value1 and item < item1:
                duplicate1.append([item.name,item1.name])
                duplicate[value] = duplicate1
            else:
                continue
def folder_path(path_name, counts, level=0):
    try:
        if not file_folder_check(path_name):
            print("Invalid folder")
            return
    except PermissionError:
        print("Permission denied")
    except OSError as error:
        print(f"File system error: {error}")
    indent = "    " * level
    try:
        for item in Path(path_name).iterdir():
            try:
                if item.is_file():
                    item_extension = item.suffix.lower()
                    category = file_categories.get(item_extension, "Others")
                    file_details(item, indent)
                    print(f"{indent}the file category : {category}\n")
                    counts[category] += 1
                    file_hash = calculate_file_hash(item)
                    file_hash_dic[item] = file_hash
                elif item.is_dir():
                    print(f"{indent}folder : {item.name}")
                    folder_path(item, counts, level + 1)
                else:
                    print("Invalid")
            except PermissionError:
                print("Permission denied")
            except OSError as error:
                print(f"File system error: {error}")                
    except PermissionError:        
        print("Permission denied")     
    except OSError as error:
        print(f"File system error: {error}")            

def main(path_name):

    counts = {
        "Images": 0,
        "Documents": 0,
        "Audio": 0,
        "Videos": 0,
        "Code": 0,
        "Archives": 0,
        "Others": 0,
    }

    folder_path(path_name, counts)

    print("\n========== FINAL SUMMARY ==========")

    for category, total in counts.items():
        print(f"{category}: {total}")
    print("\n\n")
    find_duplicate_files(file_hash_dic)
    print(duplicate)
    for item,value in duplicate.items():
        print(value)
    print("===================================")

