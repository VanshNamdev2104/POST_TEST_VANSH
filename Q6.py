city = ["Bhopal","Indore","Gwalior","Ujjain","Jabalpur","Khargone","morena","satna"]

print(city[:4])
print(city[4:])

city.append("Nashik")
print(city)

city.pop(0)
print(city)

print(tuple(city))