#-----Automate file renamer-----

# Renames all files in folder in alphabetical order with numbering
import os

while True:
    folder_path = input("Select folder name (or type 'exit' to quit): ")

    # Allow user to exit the program by typing 'exit'
    if folder_path.lower() == "exit":
        print("Program exited successfully.")
        break

    if not os.path.isdir(folder_path):
        print("Folder does not exist ")
        continue
    
    print("Selected directory : ",folder_path)

    user_input = input("Do you want to proceed (Y/N) : ")

    if user_input.lower() == "y":
        new_name = input("enter the new name of file you want to give : ")
        count = 0      

        # Sort files to maintain order
        files = sorted(os.listdir(folder_path))

        # Skip renaming program files itself
        for file in files:
            if file == "renamer.py" or file == "renamer.exe":
                continue
            
            old_path = os.path.join(folder_path, file)

            # Avoid renaming folder 
            if os.path.isfile(old_path):
                count +=1

                name,ext = os.path.splitext(file)
            
                # Create new file with numbering
                new_file_name = f"{new_name}_{count}{ext}"
                new_path = os.path.join(folder_path, new_file_name)

                if os.path.exists(new_path):
                    print("File already exists:", new_file_name)
                    continue

                # Handle exception while renaming files
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed: {file} → {new_file_name}")
                except Exception as e:
                    print("Error:", e)

        print(" Files renamed successfully!")
    else:
        print("Process Aborted")
            
    