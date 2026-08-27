from abc import ABC


class Archive(ABC):
    def __init__(self, name:str = None, size:int|float = 0):
        self.name = None
        self._extension = None
        self.size = size/1000000
        self.full_name = name

    def open(self):
        return f"Can't open the archive"

    @property
    def full_name(self):

        return f"{self.name}.{self._extension}({self.size:.2f}MB)"

    @full_name.setter
    def full_name(self, name):
        verifying_name = name.replace(" ","")

        if verifying_name.isalpha():
            self.name = name.strip()
        else:
            raise ValueError('Invalid Name')


class PDF(Archive):
    def __init__(self, name = None, size = 0):
        super().__init__(name, size)
        
    def open(self):
        self._extension = 'pdf'

    def __str__(self):
        return f"Opening the archive '{self.name}.{self._extension}'({self.size:.2f}MB) in Adobe Flash"

class DOC(Archive):
    def __init__(self, name = None, size = 0):
        super().__init__(name, size)

    def open(self):
        self._extension = 'docx'

    def __str__(self):
        return f"Opening the archive '{self.name}.{self._extension}'({self.size:.2f}MB) in Microsoft Word"
        
    
def open_archive(obj):
    try:
        obj.open()

        print(obj)
    except:
        return('Its not possible to open the archive')

      