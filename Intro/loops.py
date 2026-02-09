for i in range(5):
    print(i)

print('-'*19)

for i in range(1,6):
    print(i)

print('-'*19)

for i in range(1,6,2):
    print(i)

# Arrays - lists:

person = ["female", "hair color", "age", True]

person[0]
person[-1]
person[1:3]

person[-1] = False

person.append("hola")

person.remove("hola")

person.insert(1,"eyes color")

person.reverse()
person.count("e")
person.append("e")
person.__len__()

person.sort()
person.remove(False)

# Dictionary - same as array, def as json, ref-ed by field instead of i

persona = {
    "name" : "Alice",
    "age" : 25,
    "single" : True
}

persona["name"]="Alberto"
persona["single"]=False

persona["car"]="YES" # append
del persona["car"] # remove

print(persona.keys())
print(persona.values())
print(persona.items())
print(persona)