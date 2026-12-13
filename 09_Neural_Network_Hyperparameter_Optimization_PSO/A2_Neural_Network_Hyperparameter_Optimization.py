import random

random.seed(42)  # Reproducible output

n, T = 10, 50
x = [random.uniform(0.0001, 0.1) for _ in range(n)]
v = [0.0] * n
p_best = x[:]
g_best = min(x, key=lambda lr: (lr - 0.01) ** 2)

for _ in range(T):
    for i in range(n):
        loss = (x[i] - 0.01) ** 2
        if loss < (p_best[i] - 0.01) ** 2:
            p_best[i] = x[i]
        if loss < (g_best - 0.01) ** 2:
            g_best = x[i]
        v[i] = 0.5 * v[i] + 1.5 * random.random() * (p_best[i] - x[i]) + 1.5 * random.random() * (g_best - x[i])
        x[i] = max(0.0001, min(0.1, x[i] + v[i]))

final_best = min(x, key=lambda lr: (lr - 0.01) ** 2)
if (final_best - 0.01) ** 2 < (g_best - 0.01) ** 2:
    g_best = final_best

print("Optimal Learning Rate:", round(g_best, 6))
print("Minimum Validation Loss:", (g_best - 0.01) ** 2)
