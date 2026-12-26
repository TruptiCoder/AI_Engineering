import csv

with open("src/files/u.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "age"])
    w.writeheader()
    w.writerow({"name": "Asha", "age": 30})
    
# newline="" - It prevents unwanted blank lines between rows, particularly on windows

with open("src/files/u.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], int(row["age"]))
        
# Important concepts

# try-except with files
    # Handles missing files and permission errors
# FileNotFoundError
    # Handle files that don't exist
# Path.unlink()
    # Delete files
# Path.rename()
    # Rename files
# tempfile
    # Create temporary files
# shutil
    # Copy, move, and delete files/directories
# BytesIO
    # Work with binary data in memory
# Context managers
    # Understand how with works internally