class FileHandler:
    def __init__(self, filename):
        self.file = open(filename, 'w')
        print('File open')
    def write_data(self, data):
        self.file.write(data)
    def __del__(self):
        self.file.close()
        print('File is closed')
handler = FileHandler('Example.txt')
handler.write_data('Hello, world!')
del handler