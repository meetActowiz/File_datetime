try:
    f = open("Sample.txt")
    f.close()
    f.read()
except ValueError:
    print("File is Closed")