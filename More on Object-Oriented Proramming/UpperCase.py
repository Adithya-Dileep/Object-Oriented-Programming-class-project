class IOString():
    def __init__(self):
        self.strl=""
    def get_string(self):
        self.strl = input("Enter string : ")
    def print_string(self):
        print("Result : ", self.strl.upper())
obj = IOString()
obj.get_string()
obj.print_string()