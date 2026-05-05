class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender
        self.spouse = None
        self.children = []
        self.mother = None
        self.father = None


class FamilyTree:
    def __init__(self):
        self.members = {}

    def add_person(self, name, gender):
        person = Person(name, gender)
        self.members[name] = person
        return person

    def add_marriage(self, person1, person2):
        self.members[person1].spouse = self.members[person2]
        self.members[person2].spouse = self.members[person1]

    def add_child(self, mother_name, child_name, gender):
        if mother_name not in self.members:
            return "PERSON_NOT_FOUND"

        mother = self.members[mother_name]

        if mother.gender != "Female":
            return "CHILD_ADDITION_FAILED"

        child = Person(child_name, gender)
        child.mother = mother
        child.father = mother.spouse

        mother.children.append(child)

        if mother.spouse:
            mother.spouse.children.append(child)

        self.members[child_name] = child

        return "CHILD_ADDED"

    # 🔽 RELATIONSHIP LOGIC

    def get_siblings(self, person):
        if not person.mother:
            return []
        return [child for child in person.mother.children if child != person]

    def get_brothers(self, person):
        return [p for p in self.get_siblings(person) if p.gender == "Male"]

    def get_sisters(self, person):
        return [p for p in self.get_siblings(person) if p.gender == "Female"]

    def get_relationship(self, name, relation):
        if name not in self.members:
            return "PERSON_NOT_FOUND"

        person = self.members[name]

        if relation == "Siblings":
            result = self.get_siblings(person)

        elif relation == "Brother":
            result = self.get_brothers(person)

        elif relation == "Sister":
            result = self.get_sisters(person)

        elif relation == "Son":
            result = [c for c in person.children if c.gender == "Male"]

        elif relation == "Daughter":
            result = [c for c in person.children if c.gender == "Female"]

        else:
            return "NONE"

        if not result:
            return "NONE"

        return " ".join([p.name for p in result])
