from functools import singledispatchmethod

class Analyzer:

    @singledispatchmethod
    def analyzer(self, value):
        print(f"type value {value} can't be determined")

    @analyzer.register
    def _(self, value:int):
        print(f'{value} is integer')

    @analyzer.register
    def _(self, value:float):
        print(f'{value} is float')

    @analyzer.register
    def _(self, value:str):
        print(f'{value} is str')

    @analyzer.register
    def _(self, value: tuple|list|dict):
        print(f'{value} is a {type(value).__name__}')