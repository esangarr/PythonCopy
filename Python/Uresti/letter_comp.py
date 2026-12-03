names = []
Bnames = []

for i in range(1, 4+1):
    name = input(f"Enter name {i}: ")
    names.append(name.strip().lower())

    if name[0].lower() == "b":
        Bnames.append(name)


print(names)
print(Bnames)
print(len(Bnames))

