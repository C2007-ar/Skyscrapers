# BENCHMARK SUR 5 INSTANCES DISTINCTES
import time

def benchmark(solveur, instances, nom):
    """
    Exécute un benchmark sur plusieurs instances d'un même solveur.

    Pour chaque instance :
        - mesure le temps d'exécution,
        - vérifie que la résolution aboutit.

    Affiche ensuite :
        - le temps moyen,
        - le temps maximal,
        - le temps de chaque instance.
    """

    temps = []

    print("\n" + "=" * 60)
    print(f"Benchmark {nom}")
    print("=" * 60)

    for i, clues in enumerate(instances, start=1):

        debut = time.perf_counter()
        solution = solveur(clues)
        fin = time.perf_counter()
        print(solution)
        duree = fin - debut
        temps.append(duree)

        print(f"Instance {i} : {duree:.6f} s")

        if solution is None:
            print("   Aucune solution trouvée.")

    moyenne = sum(temps) / len(temps)
    maximum = max(temps)

    print("-" * 60)
    print(f"Temps moyen : {moyenne:.6f} s")
    print(f"Temps maximal : {maximum:.6f} s")