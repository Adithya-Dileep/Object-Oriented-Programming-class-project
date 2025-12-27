class Employee:
    def __init__(self, id, name):
        self.id = id 
        self.name = name
class fun(Employee):
    def __init__(self, id, name, email):
        super().__init__(id,name)
        self.email = email
obj = fun(101, 'Adithya', 'adithyadileep2014@gmail.com')
print(obj.id, obj.name, obj.email )