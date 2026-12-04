import random
import math

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: 10 cities with (x, y) coordinates
cities = {
    0: (60, 200), 1: (180, 200), 2: (80, 180), 3: (140, 180), 4: (20, 160),
    5: (100, 160), 6: (200, 160), 7: (140, 140), 8: (40, 120), 9: (100, 120),
}
N = len(cities)

def dist(a, b):
    return math.hypot(cities[a][0] - cities[b][0], cities[a][1] - cities[b][1])

D = [[dist(i, j) for j in range(N)] for i in range(N)]

# 2. Parameters
NUM_ANTS = 20
ALPHA = 1.0      # pheromone importance
BETA = 5.0       # heuristic importance
RHO = 0.5        # evaporation rate
Q = 100.0
TAU0 = 1.0
ITERATIONS = 100

tau = [[TAU0] * N for _ in range(N)]

def tour_length(t):
    return sum(D[t[i]][t[(i + 1) % N]] for i in range(N))

def construct():
    start = random.randrange(N)
    tour, unvisited = [start], set(range(N)) - {start}
    while unvisited:
        cur = tour[-1]
        cand = list(unvisited)
        w = [(tau[cur][j] ** ALPHA) * ((1.0 / D[cur][j]) ** BETA) for j in cand]
        nxt = random.choices(cand, weights=w)[0]   # 3. probabilistic choice
        tour.append(nxt)
        unvisited.remove(nxt)
    return tour

best_tour, best_len = None, float("inf")
for it in range(1, ITERATIONS + 1):
    tours = [construct() for _ in range(NUM_ANTS)]
    lens = [tour_length(t) for t in tours]
    for t, L in zip(tours, lens):
        if L < best_len:
            best_len, best_tour = L, t[:]
    # 4. Update pheromones: evaporation then deposit
    for i in range(N):
        for j in range(N):
            tau[i][j] *= (1 - RHO)
    for t, L in zip(tours, lens):
        for i in range(N):
            a, b = t[i], t[(i + 1) % N]
            tau[a][b] += Q / L
            tau[b][a] += Q / L
    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | Best tour length so far = {best_len:.4f}")

# 6. Output
k = best_tour.index(0)
best_tour = best_tour[k:] + best_tour[:k]
print("\n--- Best Solution ---")
print("Best route :", " -> ".join(map(str, best_tour + [best_tour[0]])))
print(f"Route length = {best_len:.4f}")
