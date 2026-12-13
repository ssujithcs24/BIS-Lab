import random

random.seed(42)  # Reproducible output

n, T = 10, 50
cells = [random.uniform(-10,10) for _ in range(n)]
for t in range(T):
    new_cells = []
    step_scale = 0.5 * (1-t/T)
    for i in range(n):
        neighbors = [cells[(i-1)%n], cells[i], cells[(i+1)%n]]
        local_best = min(neighbors, key=lambda x: x*x)
        candidate = (cells[i] + 0.5*(local_best-cells[i])
                     + random.uniform(-step_scale, step_scale))
        candidate = max(-10, min(10, candidate))
        new_cells.append(candidate if candidate*candidate
                         < cells[i]*cells[i] else cells[i])
    cells = new_cells
best = min(cells, key=lambda x: x*x)
print("Best Solution:", best)
print("Minimum Value:", best*best)
