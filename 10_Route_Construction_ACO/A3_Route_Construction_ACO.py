import random

random.seed(42)  # Reproducible output

dist = [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 3], [10, 4, 3, 0]]
pher = [[1.0] * 4 for _ in range(4)]
best_tour, best_len = None, float('inf')

for _ in range(50):
    tours = []
    for _ in range(10):
        tour = [0]
        while len(tour) < 4:
            curr = tour[-1]
            unvisited = [c for c in range(4) if c not in tour]
            weights = [pher[curr][c] * ((1.0 / dist[curr][c]) ** 2) for c in unvisited]
            tour.append(random.choices(unvisited, weights=weights)[0])
        length = sum(dist[tour[i]][tour[(i + 1) % 4]] for i in range(4))
        tours.append((tour, length))
        if length < best_len:
            best_tour, best_len = tour, length
    for i in range(4):
        for j in range(4):
            pher[i][j] *= 0.5
    for tour, length in tours:
        for i in range(4):
            a, b = tour[i], tour[(i + 1) % 4]
            pher[a][b] += 1.0 / length

print("Best Route:", best_tour)
print("Minimum Distance:", best_len)
