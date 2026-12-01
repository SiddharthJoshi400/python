#7 Write a program to copy move and delete files using shut il module

import os
import shutil

# 1. Setup: Create a sample file to work with
with open("original.txt", "w") as f:
    f.write("This is a test file.")
print("Original file created.")


# 2. COPY: Duplicate 'original.txt' to 'copied.txt'
shutil.copy("original.txt", "copied.txt")
print("File copied to 'copied.txt'.")



# 4. DELETE: Create a test folder and delete it using shutil
os.mkdir("demo_folder")
shutil.rmtree("demo_folder")
print("Folder 'demo_folder' deleted.")

# 3. MOVE: Relocate/Rename 'copied.txt' to 'moved.txt'
shutil.move("copied.txt","demo_folder")
print("File moved to 'moved.txt'.")

# Cleanup leftover test files
os.remove("original.txt")
os.remove("moved.txt")
