#Abstract class
from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class snake(animal):
    def move(self):
        print('I can crawl')
class  kangaroo(animal):
    def move(self):
        print('I can jump')
class fish(animal):
    def move(self):
        print('I can swim')
s = snake()
s.move()
k = kangaroo()
k.move()
f = fish()
f.move()