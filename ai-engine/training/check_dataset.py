import os

def count(path):
    return len(os.listdir(path))

a = count("../dataset/processed/accident")
n = count("../dataset/processed/normal")

print("Accident Images:", a)
print("Normal Images:", n)
print("Dataset Ready:", a > 100 and n > 100)
