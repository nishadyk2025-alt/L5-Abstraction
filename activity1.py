from abc import ABC, abstractclassmethod

class Abcclass(ABC):

    def print(self, x):
        print("Passed values: ", x)

    @abstractclassmethod
    def task(self):
        print("We are inside Abcclass task")

class test_class(Abcclass):
    def task(self):
        print("We are inside test_class task")

text_obj = test_class()
text_obj.task()
text_obj.print(100)