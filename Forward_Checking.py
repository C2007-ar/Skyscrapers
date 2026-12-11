from Colonne_partielle import respect_colonne_partielle
def forward_checking(Matrice, Candidat, haut, bas):
    """Vérifie si l'ajout d'une ligne candidate reste compatible avec les
    contraintes de visibilité des colonnes.

    Pour chaque colonne impactée par le candidat, on construit la colonne
    partielle correspondante (valeurs déjà posées + nouvelle valeur) et on
    la teste avec `respect_colonne_partielle`. Cela permet d'éliminer une
    ligne candidate avant même de l'ajouter à la grille, plutôt que
    d'attendre un échec plus tardif dans la recherche.

    Args:
        Matrice (list[tuple[int, ...]]): Grille partiellement construite.
        Candidat (tuple[int, ...]): Ligne candidate à tester.
        haut (Sequence[int]): Indices de visibilité depuis le haut, par
            colonne.
        bas (Sequence[int]): Indices de visibilité depuis le bas, par
            colonne.

    Returns:
        bool: True si le candidat peut être ajouté sans violer ni rendre
            impossible une contrainte de colonne, False sinon.
    """
    for i, valeur in enumerate(Candidat):
        if valeur in [Matrice[j][i] for j in range(len(Matrice))]:
            return False
                # Construction de la colonne après ajout du candidat.
        col = [Matrice[j][i] for j in range(len(Matrice))] + [valeur]
        if not respect_colonne_partielle(col, bas[5 - i], haut[i]):
            return False
    return True