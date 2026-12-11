L’ÉNIGME DES GRATTE-CIELS (N×N SKYSCRAPERS)
I. Introduction
    Le puzzle des Skyscrapers est un jeu de logique n×n s'apparentant au Sudoku, où
chaque case reçoit une hauteur d'immeuble (de 1 à n) devant respecter des contraintes
d'unicité par ligne/colonne et des contraintes de visibilité imposées par des indices
périphériques. Ce problème se modélise naturellement comme un Problème de
Satisfaction de Contraintes (CSP), ce qui permet d'appliquer des techniques classiques
d'élagage pour réduire l'espace de recherche plutôt que de subir une exploration brute.
L'objectif de ce projet est d'illustrer cette démarche de manière progressive à travers le
développement de trois solveurs successifs : une version 4×4 en backtracking pur, une
version 6×6 enrichie de forward checking, et une version 7×7 combinant une
propagation par l'algorithme AC-3 avec un backtracking final. L'enjeu central est
ainsi d'analyser l'impact de chaque technique de propagation sur la structure de la
recherche face à des grilles de tailles croissantes.
II. Résolution progressive du puzzle Skyscrapers par des techniques de satisfaction de
contraintes ( Du backtracking classique à la propagation de contraintes par AC-3)
1. Méthodologie
    La progression retenue suit une logique pédagogique : partir d'un backtracking simple,
puis introduire des mécanismes de réduction de domaine de plus en plus élaborés. Chaque
version conserve le même squelette (construction ligne par ligne, retour en arrière en cas
d'échec) mais diffère dans la manière dont les candidats sont filtrés.
1.1 Version 4×4 : backtracking classique
    Approche directe : pour chaque ligne, les permutations de 1 à 4 sont filtrées selon les
indices de visibilité gauche/droite propres à la ligne, puis la grille est construite ligne par ligne
en revenant en arrière (backtracking) dès qu'une candidate crée un conflit de colonne. Les
contraintes verticales ne sont vérifiées qu'une fois la grille complète : acceptable ici car
l'espace reste modeste (24 permutations par ligne au maximum).
1.2 Version 6×6 : backtracking et forward checking
À 6×6, le nombre de permutations par ligne atteint 720, ce qui rend une vérification
tardive trop coûteuse. Le forward checking anticipe ce problème : dès qu'une ligne candidate
est envisagée, on vérifie aussitôt, colonne par colonne, l'absence de conflit et la faisabilité de
l'indice de visibilité compte tenu des cases encore libres. Les branches condamnées sont ainsi
éliminées bien plus tôt que dans la version 4×4, avec un gain qualitatif : les échecs sont
détectés au plus près de leur cause.
1.3 Version 7×7 : propagation par AC-3 puis backtracking
La version 7×7 pousse la propagation en amont de toute recherche grâce à l'algorithme
AC-3 (Arc Consistency), qui traite chaque paire de lignes comme un arc de contrainte : une
permutation candidate est éliminée si elle n'est compatible avec aucune permutation d'uneautre ligne. Cette élimination se propage via une file d'arcs à revérifier, jusqu'à atteindre un
état d'arc-cohérence. Contrairement au forward checking, qui réagit au fil des affectations,
AC-3 élimine par avance des candidats condamnés quel que soit l'ordre d'exploration, ce
qui réduit fortement les domaines avant qu'un backtracking classique ne finalise la solution.
2. Analyse algorithmique
Les trois versions traduisent une même progression : le moment où l'information de
contrainte est exploitée. Le backtracking pur l'exploite après coup (une branche condamnée
peut se développer sur plusieurs niveaux avant d'échouer) ; le forward checking l'exploite au
fil de l'eau en vérifiant chaque affectation contre les domaines encore libres ; AC-3 l'exploite
par anticipation globale, en éliminant les candidats mutuellement incompatibles avant même
le début de la recherche. Le coût d'AC-3 est plus élevé en amont, mais largement amorti par la
réduction de l'espace exploré ensuite ; plus l'information est exploitée tôt, moins de temps est
perdu sur des branches sans issue — un effet d'autant plus déterminant que la taille de la grille
augmente.
3. Résultats expérimentaux
La moyenne sur 5 instances confirme que le temps croît fortement avec la taille : la
4×4 reste quasi instantanée (0,000478 s), la 6×6 grimpe à 0,137964 s, et la 7×7 atteint
2,250409 s malgré la pré-propagation AC-3. Ce saut montre que l'arc-cohérence
réduit les domaines sans annuler la croissance factorielle des permutations à explorer
pour une grille de cette taille. L'écart notable entre le temps moyen (2,25 s) et le
temps maximal (4,73 s) sur la 7×7 révèle en outre une forte variance selon le degré de
contrainte des indices de visibilité : certaines instances se résolvent presque
directement, d'autres exigent un backtracking résiduel plus long. Cela confirme la
conclusion du Projet 1 : la difficulté dépend moins de la taille brute que du degré de
contrainte effectif, mais cette dépendance s'efface progressivement face à l'explosion
combinatoire quand n devient grand.ont.
4. Difficultés rencontrées
    La principale difficulté a été l'explosion combinatoire liée à la génération des permutations,
dont le nombre croît de façon factorielle avec la taille de la grille. Le filtrage initial par les
indices périphériques a exigé une grande rigueur : la moindre inversion d'indice lors de la
lecture des lignes/colonnes provoquait des erreurs discrètes mais fatales.
Le forward checking a été délicat à mettre au point pour évaluer les colonnes incomplètes,
nécessitant un raisonnement par bornes optimistes/pessimistes plutôt que sur des valeurs déjà
figées.
L'assimilation et le codage d'AC-3 ont représenté le défi le plus complexe, en particulier
l'orchestration de la file d'arcs à réévaluer après chaque filtrage : les failles de logique se
traduisaient par une absence silencieuse de solution plutôt que par des erreurs explicites.
5. Conclusion
Cette progression illustre concrètement l'intérêt de la propagation de contraintes : plus
l'information est exploitée tôt (backtracking pur, puis forward checking, puis AC-3 en amont),
moins de temps est perdu sur des branches vouées à l'échec. Les résultats expérimentaux le
confirment : malgré un espace de recherche croissant, les temps d'exécution restent contenus
grâce aux techniques de filtrage adaptées à chaque taille.
Les principales difficultés — explosion combinatoire, évaluation des bornes en forward
checking, orchestration de la file d'arcs d'AC-3 — ont chacune été surmontées par une
vigilance accrue sur la logique de filtrage.