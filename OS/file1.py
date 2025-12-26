import os

file = 'file1.txt'
location = "C:\Users\HP\PycharmProjects\pythonProject/OS/1st  os program/"
path = os.path.join(location,file)
os.remove(path)