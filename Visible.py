def Visible(Liste):
    """Calcule le nombre de bâtiments visibles depuis une extrémité d'une ligne.

    Un bâtiment est "visible" depuis une extrémité de la ligne si aucun
    bâtiment plus grand ne le précède en partant de cette extrémité. On
    parcourt donc la liste dans l'ordre donné et on compte chaque nouveau
    maximum rencontré : c'est exactement la définition de la visibilité dans
    le puzzle des gratte-ciels (un immeuble plus petit est caché par un
    immeuble plus grand placé devant lui).

    Args:
        Liste (Iterable[int]): Séquence de hauteurs de bâtiments, dans
            l'ordre où l'observateur les regarde (ex: pour compter la
            visibilité depuis la droite, on passe la ligne inversée).

    Returns:
        int: Le nombre de bâtiments visibles depuis l'extrémité de départ
            de la séquence.
    """
    compteur = 0
    maximum = 0
    
    for element in Liste:
        if element > maximum:
            maximum = element
            compteur += 1
    return compteur