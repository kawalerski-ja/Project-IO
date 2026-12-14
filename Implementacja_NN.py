import time
import pandas as pd

#Wczytanie macierzy odległości z pliku Excel, uzupełnienie przekątnych zerami i konwersja do tablicy NumPy
def wczytaj(plik):
    return pd.read_excel(plik, header=0, index_col=0).fillna(0).to_numpy()

#Długość trasy z powrotem do miasta startowego
def tour_length(tour, d):
    return sum(d[tour[i], tour[(i + 1) % len(tour)]] for i in range(len(tour)))

#Najbliższy sąsiad
def nearest_neighbor(d, start):
    tour = [start]
    unvisited = set(range(len(d))) - {start}
    while unvisited:
        last = tour[-1]
        nxt = min(unvisited, key=lambda j: d[last, j])
        tour.append(nxt)
        unvisited.remove(nxt)
    return tour

for n in [48, 76, 127]:
    d = wczytaj(f"Dane/Dane_TSP_{n}.xlsx")

    t = time.time()
    wyniki = [(tour_length(t_, d), t_) for t_ in (nearest_neighbor(d, s) for s in range(len(d)))]
    czas = time.time() - t

    dlugosci = [w[0] for w in wyniki]
    best_len, best_tour = min(wyniki, key=lambda w: w[0])

    print(f"Instancja {n}: min={min(dlugosci)}, średnia={sum(dlugosci)/len(dlugosci):.1f}, "
          f"max={max(dlugosci)}, czas={czas:.3f} s")
    print("Najlepsza trasa (od 1):", [c + 1 for c in best_tour])
    print()