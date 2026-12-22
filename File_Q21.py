with open("Alphabets.txt", "w") as f:
    for i in range(ord("A"), ord("Z")+1):
        f.writelines(chr(i)+"\n")