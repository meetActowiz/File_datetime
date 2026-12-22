import os
with open("Plain.txt") as f:
    size = os.stat(os.getcwd())
    print(size.st_size)