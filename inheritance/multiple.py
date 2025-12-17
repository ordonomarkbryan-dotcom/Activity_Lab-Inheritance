class Student:
    def __init__(self, name):
        self.name = name


class Gamer:
    def __init__(self, game):
        self.game = game


class GamerStudent(Student, Gamer):
    def __init__(self, name, game):
        Student.__init__(self, name)   
        Gamer.__init__(self, game)     


def run():
    student = GamerStudent("Bryan", "Mobile Legends")
    print("Multiple Inheritance:")
    print(f"Name: {student.name}")
    print(f"Favorite Game: {student.game}")

if __name__ == "__main__":
    run()

