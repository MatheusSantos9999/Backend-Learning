"""
Represents the Teacher subclass in its own file, importing Person from another module.

Representa a subclasse Teacher em seu próprio arquivo, importando Person de outro módulo.
"""

from person import Person


class Teacher(Person):
    """
    Represents a teacher, a person with a specialty and academic level.

    Representa um professor, uma pessoa com uma especialidade e nível acadêmico.
    """
    def __init__(self, name, age, specialty, level):
        """
        Initializes the teacher with personal details, specialty, and academic level.

        Inicializa o professor com dados pessoais, especialidade e nível acadêmico.
        """
        super().__init__(name, age)
        self.specialty = specialty
        self.level = level

    def teach(self):
        """
        Prints a message announcing the teacher is beginning to teach.

        Imprime uma mensagem anunciando que o professor está começando a ensinar.
        """
        print(f'Teacher {self.name} begins teaching')

    