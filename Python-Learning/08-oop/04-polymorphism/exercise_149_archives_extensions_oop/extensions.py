"""
Defines an Archive hierarchy demonstrating polymorphic file opening across different file extensions.

Define uma hierarquia de Archive demonstrando abertura polimórfica de arquivos para diferentes extensões.
"""

from abc import ABC


class Archive(ABC):
    """
    Abstract base class representing a file archive with name validation and size in megabytes.

    Classe base abstrata que representa um arquivo com validação de nome e tamanho em megabytes.
    """

    def __init__(self, name: str = None, size: int | float = 0):
        """
        Initializes an archive with a validated name and size converted from bytes to megabytes.

        Inicializa um arquivo com nome validado e tamanho convertido de bytes para megabytes.
        """
        self.name = None
        self._extension = None
        self.size = size / 1000000
        self.full_name = name

    def open(self):
        """
        Returns a fallback message indicating the base archive cannot be opened directly.

        Retorna uma mensagem padrão indicando que o arquivo base não pode ser aberto diretamente.
        """
        return "Can't open the archive"

    @property
    def full_name(self):
        """
        Returns the formatted archive filename including extension and size in megabytes.

        Retorna o nome completo formatado do arquivo incluindo extensão e tamanho em megabytes.
        """
        return f"{self.name}.{self._extension}({self.size:.2f}MB)"

    @full_name.setter
    def full_name(self, name):
        """
        Validates that the archive name contains only letters and spaces before storing it.

        Valida se o nome do arquivo contém apenas letras e espaços antes de armazená-lo.
        """
        verifying_name = name.replace(" ", "")

        if verifying_name.isalpha():
            self.name = name.strip()
        else:
            raise ValueError('Invalid Name')


class PDF(Archive):
    """
    Represents a PDF archive opened with a PDF viewer.

    Representa um arquivo PDF aberto com um leitor de PDF.
    """

    def __init__(self, name=None, size=0):
        """
        Initializes a PDF archive with the given name and size in bytes.

        Inicializa um arquivo PDF com o nome e o tamanho em bytes fornecidos.
        """
        super().__init__(name, size)

    def open(self):
        """
        Sets the archive extension to 'pdf' to prepare it for opening.

        Define a extensão do arquivo como 'pdf' para prepará-lo para abertura.
        """
        self._extension = 'pdf'

    def __str__(self):
        """
        Returns a message describing the PDF archive being opened.

        Retorna uma mensagem descrevendo a abertura do arquivo PDF.
        """
        return f"Opening the archive '{self.name}.{self._extension}'({self.size:.2f}MB) in Adobe Reader"


class DOC(Archive):
    """
    Represents a Word document archive opened with Microsoft Word.

    Representa um arquivo de documento Word aberto com o Microsoft Word.
    """

    def __init__(self, name=None, size=0):
        """
        Initializes a DOC archive with the given name and size in bytes.

        Inicializa um arquivo DOC com o nome e o tamanho em bytes fornecidos.
        """
        super().__init__(name, size)

    def open(self):
        """
        Sets the archive extension to 'docx' to prepare it for opening.

        Define a extensão do arquivo como 'docx' para prepará-lo para abertura.
        """
        self._extension = 'docx'

    def __str__(self):
        """
        Returns a message describing the DOC archive being opened.

        Retorna uma mensagem descrevendo a abertura do arquivo DOC.
        """
        return f"Opening the archive '{self.name}.{self._extension}'({self.size:.2f}MB) in Microsoft Word"


def open_archive(obj):
    """
    Polymorphically opens an archive object and prints its opening message, handling errors gracefully.

    Abre polimorficamente um objeto de arquivo e imprime sua mensagem de abertura, tratando erros adequadamente.
    """
    try:
        obj.open()
        print(obj)
    except Exception:
        return "It's not possible to open the archive"
