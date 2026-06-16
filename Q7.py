set = {"vansh" , "vansh", "rohit","rohit","abhay","yug"}
print(set)

set.add("Adi")
set.add("samar")
print(set)


dict = {
    "vansh" : 99,
    "rohit" : 98,
    "abhay" : 97,
    "yug" : 96,
    "Adi" : 95,
    "samar" : 94
}
for name , marks in dict.items():
    if marks >= 75 :
        print("Distinct")
    elif marks >= 60:
        print("Pass")
    else :
        print("Fail")
    
