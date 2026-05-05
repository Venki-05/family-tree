from family import FamilyTree

tree = FamilyTree()

# initial family
tree.add_person("Flora", "Female")
tree.add_person("John", "Male")
tree.add_marriage("Flora", "John")

file = open("input.txt", "r")

for line in file:
    parts = line.strip().split()

    if parts[0] == "ADD_CHILD":
        print(tree.add_child(parts[1], parts[2], parts[3]))

    elif parts[0] == "GET_RELATIONSHIP":
        print(tree.get_relationship(parts[1], parts[2]))
