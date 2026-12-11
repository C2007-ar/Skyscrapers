#Phase 1 : Puzzle 4x4 avec backtrackingfrom Visible import Visible
from itertools import permutations
from Respecte import Respecte

Cas_Possibles_4 = list(permutations((1, 2, 3, 4)))
def solve_puzzle_4x4(clues):
    """Résout un puzzle Gratte-Ciels 4x4 par backtracking simple.

    Principe : pour chaque ligne, on précalcule la liste des permutations de
    (1,2,3,4) compatibles avec les indices de visibilité gauche/droite de
    cette ligne. On construit ensuite la grille ligne par ligne : à chaque
    ajout on vérifie qu'aucune valeur n'est déjà présente dans la colonne
    correspondante, et lorsque les 4 lignes sont posées, on vérifie les
    contraintes de visibilité haut/bas sur les colonnes. En cas d'échec, on
    retire la dernière ligne ajoutée (backtrack) et on essaie la candidate
    suivante.

    Args:
        clues (Sequence[int]): Tuple de 16 indices de visibilité, dans
            l'ordre [haut(4), droite(4), bas(4), gauche(4)].

    Returns:
        list[tuple[int, ...]] | None: La grille solution (liste de 4
            tuples de 4 entiers), ou None si aucune solution n'existe.

    Raises:
        IndexError: Si `clues` ne contient pas exactement 16 valeurs.
    """
    haut = clues[0:4]
    droite = clues[4:8]
    bas = clues[8:12]
    gauche = clues[12:16]
    lignes = []
    Candidats_Possibles = []
    
    # Pour chaque ligne, on construit la liste de toutes les permutations
    # compatibles avec les indices de visibilité gauche/droite. Cette étape
    # réduit considérablement le nombre de candidats avant le backtracking.
    for r in range(4):
        Clue_gauche = gauche[r]
                # Les indices de droite sont stockés dans l'ordre inverse des lignes.
        Clue_droite = droite[3 - r]
        for ligne in Cas_Possibles_4:
            if Respecte(ligne, Clue_gauche, Clue_droite):
                lignes.append(ligne)
        Candidats_Possibles.append(lignes)

    def backtrack(Matrice):
        """Construit récursivement la grille ligne par ligne (backtracking).

        Le principe peut être assimilé au parcours d'un labyrinthe : on
        avance tant que c'est possible, et on revient sur ses pas dès qu'une
        impasse est détectée.

        Args:
            Matrice (list[tuple[int, ...]]): Grille partiellement construite
                (liste des lignes déjà posées, en ordre inverse de
                construction).

        Returns:
            list[tuple[int, ...]] | None: La grille complète si une
                solution est trouvée à partir de cet état, None sinon.
        """
        Nombre_Ligne = len(Matrice)
        if Nombre_Ligne == 4:
            
            for i in range(4):
                Colonne = tuple(Matrice[j][i] for j in range(4))
                if Respecte(Colonne, bas[3 - i], haut[i]) == False:
                    return
                if Respecte(Matrice[i], gauche[i], droite[3 - i]) == False:
                    return
            Matrice.reverse()
            return Matrice
                # On essaie successivement toutes les lignes compatibles.
        for Candidat in Candidats_Possibles[Nombre_Ligne]:
            ok = True
            
            for i in range(Nombre_Ligne):
                                # Vérifie l'unicité des valeurs dans chaque colonne.
                if Candidat[i] in (Matrice[j][i] for j in range(Nombre_Ligne)):
                    ok = False
                    break
            if ok:
                Matrice.append(Candidat)
                resultat = backtrack(Matrice)
                if resultat:
                    return resultat
                Matrice.pop()

    return backtrack([])