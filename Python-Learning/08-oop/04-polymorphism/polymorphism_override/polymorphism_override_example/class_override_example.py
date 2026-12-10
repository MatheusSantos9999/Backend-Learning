"""
Defines Mother, Daughter, and Son classes demonstrating selective method overriding in inheritance.

Define as classes Mother, Daughter e Son demonstrando sobrescrita seletiva de métodos na herança.
"""


class Mother:
    """
    Represents a mother with traditional recipes for making flan and frying coxinha.

    Representa uma mãe com receitas tradicionais para fazer pudim e fritar coxinha.
    """

    def __init__(self, name: str = 'Mother'):
        """
        Initializes the person with a name.

        Inicializa a pessoa com um nome.
        """
        self.name = name

    def do_flan(self):
        """
        Prints the traditional recipe for making flan with condensed milk and syrup.

        Exibe a receita tradicional de fazer pudim com leite condensado e calda.
        """
        print(f'{self.name} makes flan with condensed milk and syrup')

    def fry_coxinha(self):
        """
        Prints the traditional method for deep-frying coxinha in soybean oil.

        Exibe o método tradicional de fritar coxinha em óleo de soja.
        """
        print(f'{self.name} deep-fries the coxinha in soybean oil')


class Daughter(Mother):
    """
    Represents a daughter who overrides the flan recipe while inheriting fry_coxinha.

    Representa uma filha que sobrescreve a receita de pudim enquanto herda fry_coxinha.
    """

    def do_flan(self):
        """
        Prints the daughter's modern pudding recipe made with powdered milk and Nutella.

        Exibe a receita moderna de pudim da filha feita com leite em pó e Nutella.
        """
        print(f'{self.name} makes pudding with powdered milk and Nutella')


class Son(Mother):
    """
    Represents a son who overrides how coxinha is fried while inheriting do_flan.

    Representa um filho que sobrescreve o modo de fritar coxinha enquanto herda do_flan.
    """

    def fry_coxinha(self):
        """
        Prints the son's method of air-frying coxinha.

        Exibe o método do filho de preparar coxinha na air fryer.
        """
        print(f'{self.name} air-fries the coxinha')
