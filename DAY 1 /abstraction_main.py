from abstraction_class import vehicle


class bike (vehicle):
    def start(self):
        print("start with kicker")

class car (vehicle) :
    def start(self):
        print("start with key")

class scooty (vehicle) :
    def start(self):
        print("start with self")