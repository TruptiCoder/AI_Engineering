# open() opens file
# "w" opens it in write mode (overwrites existing content)
# encoding="utf-8" handles unicode characters
# with automatically closes the file, even if an exception occurs
# f is the file object

with open("src/files/a.txt", "w", encoding="utf-8") as f:
    f.write("Hello,\n")
    f.write("Trupti\nWelcome To the python world!\n")
    
# r - Read (default)
# w - Write (overwrites)
# a - append to existing content
# x - Create a new file; error if it exists
# rb - Read binary
# wb - Write binary
# r+ - Read and write

# w and wb overwrite existing content