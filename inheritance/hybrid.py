class Hobby:
    def __init__(self, hobby):
        self.hobby = hobby

class Student:
    def __init__(self, name):
        self.name = name

class GamerStudent(Hobby, Student):
    def __init__(self, name, hobby, game):
        Student.__init__(self, name)
        Hobby.__init__(self, hobby)
        self.game = game

    def show(self):
        return f"{self.name} likes {self.hobby} and plays {self.game}."

def run():
    g = GamerStudent("Mark", "reading", "Mobile Legends")
    print("Hybrid Inheritance:", g.show())

if __name__ == "__main__":
    run()


