class Maze():

    def __init__(self, n : int, m : int, start : tuple, end : tuple):
        """
        On modélise le labyrinthe par un graphe d'orde n*m avec des sommets nommés de 1 à n*m représentant les cases.
        Chaque passage entre deux case i et j (i < j) est un tuple (i, j) dans self.edges.
        Si (i, j) n'apparaît pas dans self.edges, il y a alors un mur entre i et j.
        """
        self.edges = set()   #Set contenant des tuples representant les passages entre deux cases adjacentes
        self.size = (n, m)
        self.start = start
        self.end = end

        # self.generate()

    def display_term(self):
        """
        Affiche le labyrinthe dans le terminal TODO
        Piste d'amélioration : utilisation module graphique
        """
        n, m = self.size
        E = self.edges

        # Liste des possibilités d'intersections
        intersections = [" ", "╹", "╺", "┗", "╻", "┃", "┏", "┣", "╸", "┛", "━", "┻", "┓", "┫", "┳", "╋"]

        ## Affiche les murs du haut du labyrinthe
        E = self.edges
        print("┏", end="")
        for j in range(1, m):
            print("━━", end="")
            if (j, j+1) in E:
                print("━", end="")
            else:
                print("┳", end="")
        print("━━┓")

        ## Affiche chaque ligne interne
        for i in range(n-1):
            # Affiche une ligne de case / murs verticaux
            print("┃", end="")
            for j in range(1, m):
                if (i*m+j, i*m+j+1) in E:
                    print("   ", end="")
                else:
                    print("  ┃", end="")
            print("  ┃")
            # Affiche une ligne de murs horizontaux
            if (i*m+1, (i+1)*m+1) in E:
                print("┃  ", end="")
            else:
                print("┣━━", end="")
            for j in range(1, m+1):
                # Intersection entre 4 murs (ou passages)
                up = (i*m+j, i*m+j+1) not in E
                right = (i*m+j+1, (i+1)*m+j+1) not in E
                down = ((i+1)*m+j, (i+1)*m+j+1) not in E
                left = (i*m+j, (i+1)*m+j) not in E
                bin_id = up + right*2 + down*4 + left*8
                print(intersections[bin_id], end="")
                # Mur ou pas entre deux intersections
                print(("━━" if left else "  "), end="")
            print("")
        ## Affiche les murs du bas du labyrinthe
        print("┗", end="")
        for j in range(1, m):
            print("━━", end="")
            if ((n-1)*m+j, (n-1)*m+j+1) in E:
                print("━", end="")
            else:
                print("┻", end="")
        print("━━┛")


    def generate(): 
        """
        Crée aléatoirement toutes les connexions nécessaires à un labyrinthe soluble et joli TODO
        """
        pass
        # Trouver un chemin aléatoire de start à end
        # Mettre les arêtes corespondantes dans edges
        # Remplir en ajoutant des arêtes aléatoirement respectant certaines conditions

    def verify(self) -> bool:
        """
        Verifie que le labyrinthe est soluble TODO
        """

if __name__ == "__main__":
    M = Maze(3, 3, 1, 9)
    M.display_term()
