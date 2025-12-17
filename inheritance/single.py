class Bryan:
    def __init__(self, name):
        self.name = name

class GamerStudent(Bryan):
    def __init__(self, name, game):
        super().__init__(name)   
        self.game = game

def run():
    student = GamerStudent("Bryan", "Mobile Legends")
    print(f"Name: {student.name}, Favorite Game: {student.game}")

if __name__ == "__main__":
    run()

