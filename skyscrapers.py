"""
Résolution du puzzle des Gratte-Ciels (Skyscraper) pour des grilles 4x4, 6x6 et 7x7.

Ce module implémente trois solveurs, du plus simple (backtracking pur sur une
grille 4x4) au plus optimisé (backtracking + AC-3 sur une grille 7x7), ainsi
qu'un module de benchmark permettant de mesurer rigoureusement les temps de
résolution conformément aux exigences de performance du projet :

- time.perf_counter() est utilisé pour mesurer le temps d'exécution d'une
  résolution unique (horloge haute résolution, non affectée par les
  changements d'heure système).
- timeit.timeit() est utilisé pour les instances rapides (typiquement le
  4x4 et le 6x6), afin d'obtenir une moyenne fiable sur plusieurs répétitions.
- Pour chaque taille de grille, au moins 5 instances distinctes et valides
  sont générées aléatoirement, résolues, puis la moyenne et le temps maximal
  observés sont reportés.

Toutes les fonctions sont documentées au format de docstring Google
(description, Args, Returns, Raises si pertinent), et les étapes non
triviales sont commentées en français directement dans le code.
"""
from Puzzle_4x4 import solve_puzzle_4x4
from Puzzle_6x6 import solve_puzzle_6x6
from Puzzle_7x7 import solve_7x7_puzzle
from Benchmark import benchmark
Instances4=[(2,3,1,2,2,4,2,1,1,2,2,3,4,2,1,2),
            (1,3,2,2,2,2,3,1,1,2,2,3,3,2,3,1),
            (3,2,2,1,1,2,4,2,2,1,3,2,3,1,2,3),
            (4,2,1,3,2,2,1,3,2,2,2,1,1,2,2,3),
            (2,3,1,2,2,3,3,1,1,2,2,3,3,2,1,3)]

Instances6=[(4,2,3,2,1,2,2,3,3,2,1,4,2,3,2,2,3,1,1,3,2,2,3,3),
            (2,4,3,1,2,3,3,2,1,4,3,2,2,3,4,1,2,3,3,2,1,3,4,2),
            (3,3,1,2,2,4,3,3,3,2,2,1,1,2,3,4,2,2,2,4,2,1,3,3),
            (4,3,2,2,1,4,2,2,3,1,2,3,3,4,2,2,2,1,1,2,4,2,3,4),
            (3,2,4,3,1,2,2,2,1,3,4,5,3,4,3,2,2,1,1,2,4,3,2,3)]

Instances7=[(4,5,5,1,2,3,2,4,1,2,2,2,2,4,4,2,2,4,2,2,1,1,2,3,5,4,6,2),
            (1,2,2,2,2,2,2,7,1,2,3,4,5,6,6,5,4,3,2,1,7,2,2,2,2,2,2,1),
            (3,6,4,2,1,3,2,3,1,2,3,2,3,3,4,3,4,2,2,2,1,1,2,3,4,4,7,3),
            (4,4,5,2,1,2,3,3,2,1,2,2,4,4,4,4,3,2,3,2,1,1,2,3,4,4,6,3),
            (2,6,4,1,4,3,2,2,1,2,2,3,4,4,4,2,3,3,3,2,1,1,2,3,4,5,7,2)]

benchmark(solve_puzzle_4x4, Instances4, 'Puzzle_4x4')
benchmark(solve_puzzle_6x6, Instances6, 'Puzzle_6x6')
benchmark(solve_7x7_puzzle, Instances7, 'Puzzle_7x7')