from Visible import Visible
def Respecte(Liste, gauche, droite):
    """Vérifie si une ligne (ou colonne) respecte deux indices de visibilité.

    Le premier indice est comparé à la visibilité calculée en parcourant la
    liste telle quelle (donc depuis son début), le second à la visibilité
    calculée en parcourant la liste inversée (donc depuis sa fin). La
    signification spatiale exacte (haut/bas/gauche/droite) dépend de l'ordre
    dans lequel l'appelant fournit la liste et les indices : cette fonction
    reste générique et ne fait que comparer des visibilités.

    Un indice valant 0 (ou None/False) signifie "pas de contrainte" et n'est
    donc pas vérifié.

    Args:
        Liste (Sequence[int]): Ligne ou colonne de hauteurs à tester.
        gauche (int): Indice de visibilité attendu depuis le début de la
            liste (0 pour ignorer cette contrainte).
        droite (int): Indice de visibilité attendu depuis la fin de la
            liste (0 pour ignorer cette contrainte).

    Returns:
        bool: True si les deux contraintes (non nulles) sont respectées,
            False sinon.
    """
    if gauche and Visible(Liste) != gauche:
        return False
    if droite and Visible(reversed(Liste)) != droite:
        return False
    return True