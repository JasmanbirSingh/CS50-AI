import itertools
import random


class Minesweeper():
    """
    Minesweeper game representation
    """

    def __init__(self, height=8, width=8, mines=8):

        # Set initial width, height, and number of mines
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty field with no mines
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Add mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)
            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        # At first, player has found no mines
        self.mines_found = set()

    def print(self):
        """
        Prints a text-based representation
        of where mines are located.
        """
        for i in range(self.height):
            print("--" * self.width + "-")
            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")
            print("|")
        print("--" * self.width + "-")

    def is_mine(self, cell):
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """
        Returns the number of mines that are
        within one row and column of a given cell,
        not including the cell itself.
        """

        # Keep count of nearby mines
        count = 0

        # Loop over all cells within one row and column
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                # Ignore the cell itself
                if (i, j) == cell:
                    continue

                # Update count if cell in bounds and is mine
                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """
        Checks if all mines have been flagged.
        """
        return self.mines_found == self.mines


class Sentence():
    """
    Logical statement about a Minesweeper game
    A sentence consists of a set of board cells,
    and a count of the number of those cells which are mines.
    """

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        if len(self.cells) == self.count:
            return self.cells
        else:
            return set()

    def known_safes(self):
        if self.count == 0:
            return self.cells
        else:
            return set()

    def mark_mine(self, cell):
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1

    def mark_safe(self, cell):
        if cell in self.cells:
            self.cells.remove(cell)


class MinesweeperAI():
    """
    Minesweeper game player
    """

    def __init__(self, height=8, width=8):

        # Set initial height and width
        self.height = height
        self.width = width

        # Keep track of which cells have been clicked on
        self.moves_made = set()

        # Keep track of cells known to be safe or mines
        self.mines = set()
        self.safes = set()

        # List of sentences about the game known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):

        # 1) Mark the cell as a move that has been made
        self.moves_made.add(cell)

        # 2) Mark the cell as safe
        self.mark_safe(cell)

        # 3) New sentence time
        sentCells = set()

        # Loop through possible cells
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):

                if (i, j) == cell:
                    continue
                elif (i, j) in self.safes:
                    continue
                elif (i, j) in self.mines:
                    count -= 1
                    continue

                if 0 <= i < self.height and 0 <= j < self.width:
                    sentCells.add((i, j))
        
        # Add new sentence
        self.knowledge.append(Sentence(sentCells, count))

        # 4) Mark any additional cells as safe or as mines if it can be concluded based on the AI's knowledge base
        
        # Variable for while loop
        inferrable = True

        while inferrable:
            inferrable = False

            safecells = set()
            minecells = set()

            for sentence in self.knowledge:
                safecells = safecells.union(sentence.known_safes())
                minecells = minecells.union(sentence.known_mines())
            
            if safecells:
                inferrable = True
                for safe in safecells:
                    self.mark_safe(safe)
            if minecells:
                inferrable = True
                for mine in minecells:
                    self.mark_mine(mine)
            
        # Remove empty sentences
        for i in self.knowledge:
            if i.cells == set() and i.count == 0:
                self.knowledge.remove(i)
        
        # 5) Add any new sentences to the AI's knowledge base if they can be inferred from existing knowledge
        for sent1 in self.knowledge:
            for sent2 in self.knowledge:
                # Ignore if same
                if sent1.cells == sent2.cells:
                    continue
                
                # Subset check
                if sent1.cells.issubset(sent2.cells):
                    if Sentence((sent2.cells - sent1.cells), (sent2.count - sent1.count)) not in self.knowledge:
                        self.knowledge.append(Sentence((sent2.cells - sent1.cells), (sent2.count - sent1.count)))
                        inferrable = True
    

    def make_safe_move(self):
        for cell in self.safes:
            if cell not in self.moves_made:
                return cell

    def make_random_move(self):

        for i in range(0, self.height):
            for j in range(0, self.width):
                if (i, j) not in self.moves_made and (i, j) not in self.mines:
                    return (i, j)
        
        return None
