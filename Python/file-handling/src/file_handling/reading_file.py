with open("src/files/a.txt", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())
    
    print("------------------------------------")
    f.seek(0) # move cursor to start
    print(f.read()) # Read entire file
    print("------------------------------------")
    f.seek(0) # move cursor to start
    print(f.readline()) # Read one line
    print("------------------------------------")
    f.seek(0) # move cursor to start
    print(f.readlines()) # Read all lines into a list
        
# The line already contains \n. Without rstrip(), print() adds another newline
# tell() returns current cursor position