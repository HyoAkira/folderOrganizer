import os
import shutil

class Organizer:
    def __init__(self, base_path=os.getcwd()):
        self.base_path = base_path
        if not os.path.exists(base_path):
            raise ValueError("Base path does not exist.")


    def move_files(self):
        for item in os.listdir(self.base_path):
            item_path = os.path.join(self.base_path, item)
            if os.path.isfile(item_path):
                file_ext = item.split('.')[-1]
                dest_folder = os.path.join(self.base_path, file_ext)
                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)
                shutil.move(item_path, dest_folder)
        return f"All files moved to their respective folders."


if __name__ == "__main__":
    organizer = Organizer()
    print(organizer.move_files())
