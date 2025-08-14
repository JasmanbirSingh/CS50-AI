import sys

from crossword import *


class CrosswordCreator():

    def __init__(self, crossword):
        """
        Create new CSP crossword generate.
        """
        self.crossword = crossword
        self.domains = {
            var: self.crossword.words.copy()
            for var in self.crossword.variables
        }

    def letter_grid(self, assignment):
        """
        Return 2D array representing a given assignment.
        """
        letters = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            direction = variable.direction
            for k in range(len(word)):
                i = variable.i + (k if direction == Variable.DOWN else 0)
                j = variable.j + (k if direction == Variable.ACROSS else 0)
                letters[i][j] = word[k]
        return letters

    def print(self, assignment):
        """
        Print crossword assignment to the terminal.
        """
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                if self.crossword.structure[i][j]:
                    print(letters[i][j] or " ", end="")
                else:
                    print("█", end="")
            print()

    def save(self, assignment, filename):
        """
        Save crossword assignment to an image file.
        """
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 100
        cell_border = 2
        interior_size = cell_size - 2 * cell_border
        letters = self.letter_grid(assignment)

        # Create a blank canvas
        img = Image.new(
            "RGBA",
            (self.crossword.width * cell_size,
             self.crossword.height * cell_size),
            "black"
        )
        font = ImageFont.truetype("assets/fonts/OpenSans-Regular.ttf", 80)
        draw = ImageDraw.Draw(img)

        for i in range(self.crossword.height):
            for j in range(self.crossword.width):

                rect = [
                    (j * cell_size + cell_border,
                     i * cell_size + cell_border),
                    ((j + 1) * cell_size - cell_border,
                     (i + 1) * cell_size - cell_border)
                ]
                if self.crossword.structure[i][j]:
                    draw.rectangle(rect, fill="white")
                    if letters[i][j]:
                        _, _, w, h = draw.textbbox((0, 0), letters[i][j], font=font)
                        draw.text(
                            (rect[0][0] + ((interior_size - w) / 2),
                             rect[0][1] + ((interior_size - h) / 2) - 10),
                            letters[i][j], fill="black", font=font
                        )

        img.save(filename)

    def solve(self):
        """
        Enforce node and arc consistency, and then solve the CSP.
        """
        self.enforce_node_consistency()
        self.ac3()
        return self.backtrack(dict())

    def enforce_node_consistency(self):
        for i in self.domains:
            remove = []

            for j in self.domains[i]:
                if len(j) != i.length:
                    remove.append(j)
            for j in remove:
                self.domains[i].remove(j)        

    def revise(self, x, y):
        revised = False
        overs = self.crossword.overlaps[(x, y)]

        if overs == None:
            return revised
        else:
            remove = []
            
            for i in self.domains[x]:
                problem = True

                for j in self.domains[y]:
                    if i[overs[0]] == j[overs[1]]:
                        problem = False
                
                if problem:
                    remove.append(i)
                    revised = True
            
            for i in remove:
                self.domains[x].remove(i)
        
        return revised

    def ac3(self, arcs=None):
        if arcs == None:
            queue = []

            for i in self.domains:
                for j in self.domains:
                    if i != j:
                        queue.append((i, j))
        else:
            queue = arcs

        doneArcs = []
        
        for i in queue:
            if self.revise(i[0], i[1]):
                if not self.domains[i[0]]:
                    return False
                
                queue += doneArcs
                doneArcs = [i]
            else:
                doneArcs.append(i)
        
        return True        

    def assignment_complete(self, assignment):
        for i in self.domains:
            if i not in assignment:
                return False
        
        return True

    def consistent(self, assignment):
        used = []

        for variable in assignment:
            if assignment[variable] in used:
                return False
            else:
                used.append(assignment[variable])
            
            if len(assignment[variable]) != variable.length:
                return False
            
            for neighbour in self.crossword.neighbors(variable):
                if neighbour in assignment:
                    if assignment[variable][self.crossword.overlaps[variable, neighbour][0]] != assignment[neighbour][self.crossword.overlaps[variable, neighbour][1]]:
                        return False
            
        return True

    def order_domain_values(self, var, assignment):
        heurisitic = {}

        for value in self.domains[var]:
            heurisitic[value] = 0

            for neighbour in self.crossword.neighbors(var) - set(assignment):
                for neighbourValue in self.domains[neighbour]:
                    if value == neighbourValue or value[self.crossword.overlaps[var, neighbour][0]] != neighbourValue[self.crossword.overlaps[var, neighbour][1]]:
                        heurisitic[value] += 1
            
        return sorted(list(heurisitic.keys()), key=lambda x : heurisitic[x])
        
    def select_unassigned_variable(self, assignment):
        emptyVars = list(set(self.domains.keys()) - set(assignment.keys()))

        emptyVars.sort(key = lambda x: (len(self.domains[x]), -len(self.crossword.neighbors(x))))

        return emptyVars[0]

    def backtrack(self, assignment):
        if self.assignment_complete(assignment):
            return assignment

        variable = self.select_unassigned_variable(assignment)
        for value in self.order_domain_values(variable, assignment):
            assignment[variable] = value
            if self.consistent(assignment):
                result = self.backtrack(assignment)
                if result:
                    return result
            del assignment[variable]
        return None
        

def main():

    # Check usage
    if len(sys.argv) not in [3, 4]:
        sys.exit("Usage: python generate.py structure words [output]")

    # Parse command-line arguments
    structure = sys.argv[1]
    words = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) == 4 else None

    # Generate crossword
    crossword = Crossword(structure, words)
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()

    # Print result
    if assignment is None:
        print("No solution.")
    else:
        creator.print(assignment)
        if output:
            creator.save(assignment, output)


if __name__ == "__main__":
    main()
