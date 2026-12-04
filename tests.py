from generate import Maze

def test_display_term():
    M = Maze(2, 2, 1, 3)
    M.edges |= {(1, 2), (3, 4), (2, 4)}
    M.display_term()
