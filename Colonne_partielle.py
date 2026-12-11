from Visible import Visible
def respect_colonne_partielle(col, indice_haut, indice_bas):
    """Vérifie si une colonne partiellement remplie peut encore respecter
    ses indices de visibilité.

    Contrairement à `Respecte`, cette fonction accepte une colonne
    incomplète et calcule des bornes optimistes : elle élimine une branche
    de recherche dès qu'il devient impossible de satisfaire un indice,
    même si toutes les cases ne sont pas encore remplies (principe du
    forward checking).

    Args:
        col (list[int]): Valeurs déjà placées dans la colonne, du haut
            vers le bas.
        indice_haut (int): Indice de visibilité attendu depuis le haut de
            la colonne (0 pour ignorer).
        indice_bas (int): Indice de visibilité attendu depuis le bas de la
            colonne (0 pour ignorer, seulement vérifiable une fois la
            colonne complète).

    Returns:
        bool: False si un indice est déjà impossible à satisfaire (ou
            violé), True sinon.
    """
        # Nombre de cases restant à remplir dans la colonne.
    restants = 6 - len(col)
    if indice_haut:
        visibles = Visible(col)
        
                # Même en complétant idéalement la colonne, l'indice est inatteignable.
        if visibles + restants < indice_haut:
            return False
        
        if visibles > indice_haut:
            return False
        if len(col) == 6 and visibles != indice_haut:
            return False

    if indice_bas and len(col) == 6:
        
        visibles_bas = Visible(reversed(col))
        if visibles_bas > indice_bas:
            return False
        if len(col) == 6 and visibles_bas != indice_bas:
            return False
    return True