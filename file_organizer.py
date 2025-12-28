import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename="operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def organize_files(folder_path):
    try:
        if not os.path.exists(folder_path):
            print("❌ Folder does not exist.")
            return

        files = os.listdir(folder_path)

        if not files:
            print("📂 Folder is empty.")
            return

        # File type categories
        file_types = {
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Documents": [".pdf", ".docx", ".txt"],
            "Videos": [".mp4", ".mkv", ".avi"]
        }

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                moved = False
                for folder, extensions in file_types.items():
                    if file.lower().endswith(tuple(extensions)):
                        dest_folder = os.path.join(folder_path, folder)
                        os.makedirs(dest_folder, exist_ok=True)
                        shutil.move(file_path, os.path.join(dest_folder, file))
                        logging.info(f"Moved {file} to {folder}")
                        moved = True
                        break

                if not moved:
                    other_folder = os.path.join(folder_path, "Others")
                    os.makedirs(other_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(other_folder, file))
                    logging.info(f"Moved {file} to Others")

        print("✅ Files organized successfully!")

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print("⚠️ An error occurred. Check log file.")

if __name__ == "__main__":
    folder_path = input("Enter folder path to organize: ")
    organize_files(folder_path)
