# Phase finale : Puzzle 7x7 avec AC-3 + backtracking
from itertools import permutations
from Respecte import Respecte


Permutations_7 = list(permutations((1, 2, 3, 4, 5, 6, 7)))


def solve_7x7_puzzle(clues):
    """Résout un puzzle Gratte-Ciels 7x7 grâce à un filtrage AC-3 suivi
    d'un backtracking.

    Étapes :
        1. Pour chaque ligne, on calcule l'ensemble des permutations de
           (1..7) compatibles avec ses indices gauche/droite.
        2. L'algorithme AC-3 élimine ensuite les permutations d'une ligne
           qui ne peuvent être compatibles avec AUCUNE permutation d'une
           autre ligne (arc-consistance), réduisant fortement l'espace de
           recherche avant même de commencer le backtracking.
        3. Le backtracking construit enfin la grille ligne par ligne parmi
           les candidats restants, et valide les contraintes de colonnes
           une fois la grille complète.

    Args:
        clues (Sequence[int]): Tuple de 28 indices de visibilité, dans
            l'ordre [haut(7), droite(7), bas(7), gauche(7)].

    Returns:
        list[tuple[int, ...]] | None: La grille solution (liste de 7
            tuples de 7 entiers), ou None si aucune solution n'existe.

    Raises:
        IndexError: Si `clues` ne contient pas exactement 28 valeurs.
    """
    haut = clues[0:7]
    droite = clues[7:14]
    bas = clues[14:21]
    gauche = clues[21:28]

    Candidats_Possibles = []
    for r in range(7):
        Candidats = [p for p in Permutations_7
                     if Respecte(p, gauche[6 - r], droite[r])]
        Candidats_Possibles.append(Candidats)

    Résultat = []
    Colonnes = [set() for _ in range(7)]

    def Compatibles(perm1, perm2):
        """Indique si deux lignes peuvent coexister dans la grille.

        Deux lignes sont compatibles si elles ne partagent aucune valeur
        identique à la même position de colonne (sinon la colonne
        contiendrait un doublon).

        Args:
            perm1 (tuple[int, ...]): Première ligne candidate.
            perm2 (tuple[int, ...]): Seconde ligne candidate.

        Returns:
            bool: True si aucune colonne ne contient la même valeur pour
                les deux lignes, False sinon.
        """
                # Deux lignes sont incompatibles si elles possèdent la même valeur
        # dans une même colonne.
        for col in range(7):
            if perm1[col] == perm2[col]:
                return False
        return True

    def AC_3():
        """Applique l'algorithme d'arc-consistance AC-3 entre les lignes.

        Pour chaque paire de lignes (i, j), on retire de la liste des
        candidats de i toute permutation qui n'est compatible avec AUCUNE
        permutation restante de j. Si une ligne perd un candidat, on
        replace dans la file toutes les paires (k, i) à revérifier, car la
        réduction des candidats de i peut à son tour rendre certains
        candidats de k incompatibles. L'algorithme termine lorsque plus
        aucune réduction n'est possible (point fixe).

        Returns:
            None: Cette fonction modifie `Candidats_Possibles` en place et
                ne retourne rien.
        """
                # Initialisation de tous les arcs à traiter par AC-3.
        queue = [(i, j) for i in range(7) for j in range(7) if i != j]
        while queue:
            i, j = queue.pop(0)
                        # Mémorise les candidats devenus incompatibles.
            À_Supprimer = []
            for perm_i in Candidats_Possibles[i]:
                                # Aucun support trouvé : ce candidat est supprimé.
                if not any(Compatibles(perm_i, perm_j) for perm_j in Candidats_Possibles[j]):
                    À_Supprimer.append(perm_i)
            if À_Supprimer:
                for perm in À_Supprimer:
                    Candidats_Possibles[i].remove(perm)
                if not Candidats_Possibles[i]:
                    return
                                # Réinsère les arcs affectés par cette suppression.
                for k in range(7):
                    if k != i and k != j and (k, i) not in queue:
                        queue.append((k, i))

    def Peut_Être_Ajouter(perm):
        """Vérifie qu'une ligne candidate ne crée pas de doublon de colonne.

        Args:
            perm (tuple[int, ...]): Ligne candidate à tester.

        Returns:
            bool: True si aucune valeur de `perm` n'est déjà présente dans
                sa colonne respective, False sinon.
        """
        for col in range(7):
            if perm[col] in Colonnes[col]:
                return False
        return True

    def colonnes_valides():
        """Vérifie que toutes les colonnes de la grille complète respectent
        leurs indices de visibilité haut/bas.

        Returns:
            bool: True si toutes les colonnes respectent leurs contraintes,
                False sinon.
        """
        for col in range(7):
            colonne = [Résultat[row][col] for row in range(7)]
            if not Respecte(colonne, haut[col], bas[6 - col]):
                return False
        return True

    def backtrack(Indice_Ligne):
        """Construit récursivement la grille ligne par ligne parmi les
        candidats filtrés par AC-3.

        Args:
            Indice_Ligne (int): Indice de la ligne à poser à cet appel.

        Returns:
            bool: True si une solution complète a été trouvée (auquel cas
                elle est disponible dans `Résultat`), False sinon.
        """
        if Indice_Ligne == 7:
            return colonnes_valides()

        for perm in Candidats_Possibles[Indice_Ligne]:
            if Peut_Être_Ajouter(perm):
                Résultat.append(perm)
                                # Mémorise les valeurs présentes dans chaque colonne.
                for col in range(7):
                    Colonnes[col].add(perm[col])

                if backtrack(Indice_Ligne + 1):
                    return True

                                # Retour arrière : annule les modifications effectuées.
                Résultat.pop()
                for col in range(7):
                    Colonnes[col].discard(perm[col])

        return False

    AC_3()

    if backtrack(0):
        return [tuple(ligne) for ligne in Résultat]
    return None