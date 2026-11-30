class Maze():

    def __init__(self, n : int, m : int, start : tuple, end : tuple):
        
        self.edges = set()   #Set contenant des tuples representant les passages entre deux cases adjacentes
        self.size = (n, m)
        self.start = start
        self.end = end

    def display(self):
        """
        Affiche le labyrinthe dans le Terminal TODO
        """
        pass

    def generate(self):
        """
        Crée aléatoirement toutes les connexions nécessaires à un labyrinthe soluble et joli TODO
        """
        pass

    def verify(self) -> bool:
        """
        Verifie que le labyrinthe est soluble TODO
        """

    