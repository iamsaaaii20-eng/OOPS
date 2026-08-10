from abc import ABC  , abstractmethod

#abstraction class => cant create a object
@abstractmethod
class vehicle (ABC):
    def start(self):
        pass

    # abstractmethod
    def display(self):
        print("iam calling from abstrction class")
        