studentinfo = {
    "Hujaifa":{
        "name": "Hujaifa",
        "rool": 420,
        "class": 11,
        "birthday": "2008-06-06",
        "age": 18
    },
    "Rakiba":{
        "name": "Rakiba",
        "rool": 12,
        "class": 8,
        "birthday": "2011-03-05",
        "age": 20,
        "city": "dhaka"
    }
}
print(studentinfo["Hujaifa"]["age"])
print(studentinfo["Rakiba"]["birthday"])
print(studentinfo["Rakiba"]["city"])
print(studentinfo["Rakiba"])
print(studentinfo["Hujaifa"])
print(studentinfo["Hujaifa"]["name"])

x= studentinfo.get("Hujaifa")
print(x)

y=studentinfo.keys()
print(y)

z=studentinfo.values()
print(z)

studentinfo.update({"Hujaifa":"Hujaifa is an cse student"})
print(studentinfo["Hujaifa"])

studentinfo.pop("Hujaifa")
print(studentinfo)

studentinfo.popitem()
#studentinfo.popitem()
print(studentinfo)

# Dictionary loop
myloop ={
    "som1" :10,
    "som2" :20,
    "som3":30,
    "som4" :40
}

for x in myloop:
    print(x)

for z in myloop.values():
    print(z)

for y in myloop.items():
    print(y)


myloop["som5"]=50

print(myloop)

a = {'name' : 'John', 'age' : '20'}
b = {'name' : a, 'age' : '23'}
customers = {'c1' : a, 'c2' : b}

print(a['age'])
# Master logick
print(customers['c2']['name']['age'])

