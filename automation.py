import os
import shutil

source = r"C:\Users\ammut\OneDrive\Desktop\python"
destination = r"C:\Users\ammut\OneDrive\Pictures"

if not os.path.exists(destination):
    os.makedirs(destination)

print("Files in source:", os.listdir(source))

for file in os.listdir(source):
    if file.lower().endswith((".jpg", ".jpeg", ".png")):
        shutil.move(os.path.join(source, file), destination)
        print("Moved:", file)

print("Done!")
