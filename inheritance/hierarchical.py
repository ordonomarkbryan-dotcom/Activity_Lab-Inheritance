class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def study(self):
        return f"{self.name} is studying."

class Teacher(Person):
    def teach(self):
        return f"{self.name} is teaching."

def run():
    s = Student("Mark")
    t = Teacher("Mr. Havir")
    print("Hierarchical Inheritance:", s.study())
    print("Hierarchical Inheritance:", t.teach())

if __name__ == "__main__":
    run()
