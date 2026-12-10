"""
Creates a Book class that simulates turning pages, tracking progress until the end of the book.

Cria uma classe Book que simula virar as páginas, acompanhando o progresso até o fim do livro.
"""

from rich import print
from time import sleep

class Book:
    """
    Represents a book with a title and page count, allowing the reader to move forward page by page.

    Representa um livro com título e número de páginas, permitindo que o leitor avance página por página.
    """

    def __init__(self, title, pages):
        """
        Initializes the book with its title and total pages, starting on page 1.

        Inicializa o livro com seu título e total de páginas, começando na página 1.
        """
        self.title = title
        self.total_pages = pages
        self.current_page = 1

        print(f':open_book: [blue]You open the book [red]{self.title}[/] that has [green]{self.total_pages}[/] pages, you are on[/] [red]page {self.current_page}[/]')

      
    def forward_page(self, quantity):
        """
        Advances the current page by the given quantity, stopping early if the end of the book is reached.

        Avança a página atual pela quantidade informada, parando antes se o fim do livro for alcançado.
        """

        count = 0
        for pg in range(0, quantity, 1):
            if not self.book_end():
                self.current_page += 1
                print(f'Page {self.current_page} :arrow_forward: ', end = '')
                sleep(0.2)
                count += 1
        print(f'[blue] You advanced {count} pages and are now on [yellow]page {self.current_page}[/][/blue] ')

        if self.book_end():
            print(f':closed_book: [red] You have reached the end of the book {self.title}[/red]')


    def book_end(self) -> bool:
        """
        Checks whether the reader has reached the last page of the book.

        Verifica se o leitor chegou à última página do livro.
        """

        return self.current_page == self.total_pages 

                    
book = Book('Peoples by Nicolas', 20)
book.forward_page(5)
book.forward_page(10)
book.forward_page(30)

