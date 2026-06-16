import os
with open ("empolyee.txt" , "w") as f:
    f.write("vansh 50000 \n")
    f.write("rohit 60000\n")
    f.write("abhay 70000\n")
    f.write("yug 45000\n")
    f.write("Adi 40000\n")

with open ("empolyee.txt" , "r") as f:
    print(f.read())
with open ("empolyee.txt" , "a") as f:
    f.write("samar 35000\n")
    f.write("gourav 50000\n")

with open ("empolyee.txt" , "r") as f:
    print(f.read())

if os.path.exists("empolyee.txt"):
    os.remove("empolyee.txt")
    print("File Removed")
else:
    print("File not found")


    