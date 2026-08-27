class Node:
    """Representa um nó de uma lista simplesmente encadeada.

    Cada nó armazena uma posição (x, y) e uma referência para o próximo nó.

    Attributes:
        x (int): Coordenada X da posição.
        y (int): Coordenada Y da posição.
        next (Node | None): Referência para o próximo nó da lista.
    """

    def __init__(self, x: int, y: int):
        """Inicializa um novo nó.

        Args:
            x: Coordenada X.
            y: Coordenada Y.
        """
        self.x = x
        self.y = y
        self.next = None

class LinkedList:
    """Lista simplesmente encadeada usada para representar o corpo da cobra.

    Mantém referências para o início (head) e o fim (tail) da lista,
    além do tamanho atual.

    Attributes:
        head (Node | None): Primeiro nó da lista.
        tail (Node | None): Último nó da lista.
        size (int): Quantidade de nós na lista.
    """

    def __init__(self):
        """Inicializa uma lista encadeada vazia."""
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, x: int, y: int):
        """Adiciona um novo nó no final da lista.

        Args:
            x: Coordenada X do novo nó.
            y: Coordenada Y do novo nó.
        """
        new_node = Node(x, y)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def prepend(self, x: int, y: int):
        """Adiciona um novo nó no início da lista (nova cabeça da cobra).

        Args:
            x: Coordenada X do novo nó.
            y: Coordenada Y do novo nó.
        """
        new_node = Node(x, y)
        new_node.next = self.head
        self.head = new_node
        if not self.tail:
            self.tail = new_node
        self.size += 1

    def remove_tail(self):
        """Remove o último nó da lista (rabo da cobra).

        Não faz nada caso a lista esteja vazia.
        """
        if not self.head:
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next != self.tail:
                current = current.next
            current.next = None
            self.tail = current
        self.size -= 1

    def contains(self, x: int, y: int) -> bool:
        """Verifica se existe um nó com a posição informada.

        Args:
            x: Coordenada X a ser procurada.
            y: Coordenada Y a ser procurada.

        Returns:
            True se a posição existir na lista, False caso contrário.
        """
        current = self.head
        while current:
            if current.x == x and current.y == y:
                return True
            current = current.next
        return False

    def get_positions(self) -> list[tuple[int, int]]:
        """Retorna uma lista com todas as posições armazenadas.

        Returns:
            Lista de tuplas (x, y) na ordem da lista encadeada.
        """
        positions = []
        current = self.head
        while current:
            positions.append((current.x, current.y))
            current = current.next
        return positions

import random
import os
import time

class SnakeGame:
    """Jogo da cobrinha implementado com lista simplesmente encadeada.

    Attributes:
        width (int): Largura do tabuleiro.
        height (int): Altura do tabuleiro.
        snake (LinkedList): Corpo da cobra.
        direction (str): Direção atual do movimento.
        food (tuple[int, int]): Posição atual da comida.
        score (int): Pontuação do jogador.
        game_over (bool): Indica se o jogo terminou.
    """

    def __init__(self, width: int = 12, height: int = 8):
        """Inicializa o jogo.

        Args:
            width: Largura do tabuleiro. Padrão é 12.
            height: Altura do tabuleiro. Padrão é 8.
        """
        self.width = width
        self.height = height
        self.snake = LinkedList()
        # Começa com 3 segmentos
        self.snake.append(5, 4)
        self.snake.append(4, 4)
        self.snake.append(3, 4)
        self.direction = "RIGHT"
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False

    def spawn_food(self) -> tuple[int, int]:
        """Gera uma nova posição aleatória para a comida.

        A posição gerada não pode coincidir com nenhuma parte do corpo da cobra.

        Returns:
            Tupla (x, y) com a posição da comida.
        """
        while True:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            if not self.snake.contains(x, y):
                return (x, y)

    def change_direction(self, new_dir: str):
        """Altera a direção da cobra, impedindo inversão direta.

        Args:
            new_dir: Nova direção ("UP", "DOWN", "LEFT" ou "RIGHT").
        """
        opposites = {
            "UP": "DOWN", "DOWN": "UP",
            "LEFT": "RIGHT", "RIGHT": "LEFT"
        }
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def move(self):
        """Realiza um movimento da cobra.

        Atualiza a posição da cabeça, verifica colisões e trata o crescimento
        caso a cobra tenha comido a comida.
        """
        head = self.snake.head
        new_x, new_y = head.x, head.y

        if self.direction == "UP":
            new_y -= 1
        elif self.direction == "DOWN":
            new_y += 1
        elif self.direction == "LEFT":
            new_x -= 1
        elif self.direction == "RIGHT":
            new_x += 1

        # Colisão com parede
        if new_x < 0 or new_x >= self.width or new_y < 0 or new_y >= self.height:
            self.game_over = True
            return

        # Colisão com o próprio corpo
        if self.snake.contains(new_x, new_y):
            self.game_over = True
            return

        # Comeu a comida?
        if (new_x, new_y) == self.food:
            self.snake.prepend(new_x, new_y)   # Cresce
            self.score += 10
            self.food = self.spawn_food()
        else:
            self.snake.prepend(new_x, new_y)
            self.snake.remove_tail()

    def draw(self):
        """Desenha o estado atual do jogo no terminal."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Score: {self.score}   Tamanho: {self.snake.size}")
        print("+" + "-" * self.width + "+")

        body = set(self.snake.get_positions())

        for y in range(self.height):
            print("|", end="")
            for x in range(self.width):
                if (x, y) == (self.snake.head.x, self.snake.head.y):
                    print("@", end="")          # Cabeça
                elif (x, y) in body:
                    print("o", end="")          # Corpo
                elif (x, y) == self.food:
                    print("*", end="")          # Comida
                else:
                    print(" ", end="")
            print("|")

        print("+" + "-" * self.width + "+")
        print("Controles: W A S D | Q para sair")

def main():
    """Função principal que inicia e executa o loop do jogo."""
    game = SnakeGame()

    print("=== SNAKE COM LISTA ENCADEADA ===")
    print("Implementação real com Node + LinkedList")
    time.sleep(2)

    while not game.game_over:
        game.draw()

        # Controles simples (sem getch para manter portável)
        cmd = input("Direção: ").strip().lower()

        if cmd == "w":
            game.change_direction("UP")
        elif cmd == "s":
            game.change_direction("DOWN")
        elif cmd == "a":
            game.change_direction("LEFT")
        elif cmd == "d":
            game.change_direction("RIGHT")
        elif cmd == "q":
            break

        game.move()

    game.draw()
    print("\nGame Over!")
    print(f"Pontuação final: {game.score}")

if __name__ == "__main__":
    main()