try:
    klu1 = open("file.txt","r+")
    try:
        klu1.write("xyzThis is Y22-S35 Section PFSD Class")
    finally:
        klu1.close()
except IOError:
    print("File not found")
else:
    print("The file opened successfully")
    klu1.close()
