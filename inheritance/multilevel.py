class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name):
        super().__init__(name)


class GamerStudent(Student):
    def play(self):
        return f"{self.name} is gaming."


def run():
    g = GamerStudent("Mark")
    print("Multilevel Inheritance:", g.play())


if __name__ == "__main__":
    run()

