#list data structure
from xml.dom.minidom import ProcessingInstruction

fruits = ["apple","mango", "pinneapple", "cherry"]
print(fruits)
fruits[2]="apples"
print(f"i love eating {fruits[2]}")
#list is ordered
#list is changeable
# list  has indexes

# tuple data structure
cars=("jwagon", "Audi","BMW","Jaguar")
print(cars)
print(f" my dream car is {cars[2]}")
# tuple have indexes
# tuple are ordered
# tuple are unchangable

#set data structure
computures={"Hp","Lenovo","Toshiba","Dell","Acer"}
print(computures)
#set is unordered

#dictinary data structure
staff= {"name":"Tabbie","age":"23","gender":"female"}
print(staff)

print(f"staff name:{staff['name']}")
print(f"staff name:{staff['age']}")
print(f"staff name:{staff['gender']}")
