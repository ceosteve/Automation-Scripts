import json
from pathlib import Path
import shutil

CATEGORIES = {
    "Images":[".jpg", ".png", ".jpeg", ".gif", ".bmp", ".svg"],
    "Videos":[".mp4", ".mkv", ".mov", ".avi"],
    "Documents":[".pdf", ".docx", ".doc", ".txt", ".pptx",".xlsx"],
    "Audio":[".mp3", ".wav", ".aac"],
    "Code": [".py", ".html", ".css", ".java", ".cpp", ".ts", ".js"],
    "Design_files": [".sldprt", ".sldasm", ".slddrw"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
}


def get_category(extension):
    for category, ext_list in CATEGORIES.items():
        if extension.lower() in ext_list:
            return category
    return "Others"

def scan_and_organize_folders():
    path_input = input("Enter folder path: ").strip()
    path_input = path_input.strip('"').replace("\\", "/")
    folder = Path(path_input)

    if not folder.exists() or not folder.is_dir():
        print ("Folder does not exist")
        return False
    
    print (f"\n Folder Found. Organizing the folder now...\n")

    for file in folder.rglob("*"):
        if file.is_file():
            extension = file.suffix.lower().lstrip(".")
            category = get_category("." + extension)

        # create folders within the main folder entered
            category_folder = folder/category
            category_folder.mkdir(exist_ok=True)
        # create subfolders within the main folder
            subfolder = category_folder/extension
            subfolder.mkdir(exist_ok=True)

            new_location = subfolder/ file.name
            shutil.move(str(file), str(new_location))

    print (f"\n Organized folder {folder}\n")

    return True



def run_organizer():
    while True:
        scan_and_organize_folders()
         
        cont = input(f"\n Do you want to organize another folder (y/n)?  ").strip().lower()
        if cont != "y":
            print ("Exiting")
            break
    
if __name__ == "__main__":
    run_organizer()  

