import pandas as pd

#Wczytanie macierzy odległości z pliku Excel, uzupełnienie przekątnych zerami i konwersja do tablicy NumPy
d = pd.read_excel("Dane/Dane_TSP_76.xlsx", header=0, index_col=0).fillna(0).to_numpy()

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

d29 = d[:29, :29]                  
tour = nearest_neighbor(d29, 0)    
print("Trasa:", [c + 1 for c in tour])
print("Długość:", tour_length(tour, d29))