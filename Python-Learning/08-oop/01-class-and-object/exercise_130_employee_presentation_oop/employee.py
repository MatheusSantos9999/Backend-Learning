"""
Creates an Employee class demonstrating class attributes vs instance attributes, with a method to display a presentation.

Cria uma classe Employee demonstrando atributos de classe vs atributos de instância, com um método para exibir uma apresentação.
"""


from rich import print


class Employee:
    """
    Represents a company employee with a shared class attribute and individual instance attributes.

    Representa um funcionário da empresa com um atributo de classe compartilhado e atributos de instância individuais.
    """

    #Class Attribute
    company = 'Curso em video'

    def __init__(self, name, job_title, company_sector):
        """
        Initializes the employee with name, job title, and company sector.

        Inicializa o funcionário com nome, cargo e setor da empresa.
        """
        # Instance Attributes
        self.name = name
        self.job_title = job_title
        self.company_sector = company_sector

    def presentation(self) -> str:
        """
        Returns a formatted introduction message for the employee.

        Retorna uma mensagem de apresentação formatada do funcionário.
        """
        return f'\n:handshake: hello my name is [blue]{self.name}[/], I am a {self.job_title} from the sector of {self.company_sector} at {self.__class__.company}'
    
        
mary = Employee('Mary', 'programmer', 'IT')
print(mary.presentation())

henry = Employee('Henry', 'data analyst', 'IT')
print(henry.presentation())

