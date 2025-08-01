
import os
import zipfile

# Function to extract zip files
def extract_zip(file_path, destination_folder):
    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall(destination_folder)
    print(f"File {file_path} has been extracted to {destination_folder}")

# Function to recursively extract zip files in a folder and its subfolders
def extract_in_folder(folder_path):
    # Check all files in the current folder
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if zipfile.is_zipfile(file_path):  # If it's a zip file
            folder_name = os.path.splitext(filename)[0]
            new_folder_path = os.path.join(folder_path, folder_name)

            # Create the folder if it doesn't exist
            if not os.path.exists(new_folder_path):
                os.makedirs(new_folder_path)

            # Extract the zip file
            extract_zip(file_path, new_folder_path)

            # Delete the zip file after extraction
            os.remove(file_path)
            print(f"Zip file {filename} has been deleted after extraction.")

            # Recursively look for more zip files inside the newly created folder
            extract_in_folder(new_folder_path)

        # Also delete zip files inside the newly created folder
        elif filename.endswith('.zip'):
            os.remove(file_path)
            print(f"Zip file {filename} inside folder {folder_path} has been deleted.")

    # After extracting all files, recursively explore subfolders
    for root, dirs, files in os.walk(folder_path):
        for dir_name in dirs:
            subfolder_path = os.path.join(root, dir_name)
            extract_in_folder(subfolder_path)

# Main function to start the extraction process
def main():
    # Get folder path from user input
    folder_path = input("Please provide the folder path containing zip files: ")

    # Check if the folder exists
    if not os.path.exists(folder_path):
        print("The provided folder path does not exist. Please check and try again.")
        return

    # Start extracting files in the provided folder
    extract_in_folder(folder_path)

# Run the program
if __name__ == "__main__":
    main()
