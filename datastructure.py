# list datastructure
# changable/mutable
# ordered, indexes

myproducts=["apple", "banana", "mango", "orange"]
print(myproducts)
myproducts.pop()
myproducts[1]="ginger"
print(f"I like drinking tea that has {myproducts[1]}")
print(myproducts)

# tuple datastructures
# ordered has indexes
# unchangeable/immutable

countries={"Kenya", "Uganda", "Tanzania"}
# countries[0]="usa"
print(countries)

# set datastructures
# avoid duplicates
# non ordered
computers={"hp", "lenovo", "dell", "hp"}
print(computers)

# dictionary datastructures
customer={
    "name":"Angel",
    "age":"19",
    "city":"Nairobi",
    "profession":"Full stack developer",
    "salary":"300000"
}
print(f"customer name: {customer ['name']}")
print(f"customer age: {customer ['age']}")
print(f"customer city: {customer ['city']}")
print(f"customer profession: {customer ['profession']}")
print(f"customer salary: {customer ['salary']}")

myfruits={"banana", "mango", "orange", "apple", "melon"}
for m in myfruits:
    print(f"I have {m}")