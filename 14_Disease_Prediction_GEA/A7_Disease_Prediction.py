import random

random.seed(42)  # Reproducible output

data = [([0.2, 0.8, 0.1], 0), ([0.9, 0.2, 0.8], 1), ([0.1, 0.9, 0.2], 0), ([0.85, 0.3, 0.75], 1)]
pop = [[random.randint(0, 2), random.random()] for _ in range(10)]

fit = lambda c: sum((x[c[0]] > c[1]) == y for x, y in data) / len(data)

for _ in range(50):
    pop.sort(key=fit, reverse=True)
    pop = pop[:2] + [
        [random.choice(pop[:4])[0], max(0, min(1, random.choice(pop[:4])[1] + random.uniform(-0.1, 0.1)))]
        for _ in range(8)
    ]

best = max(pop, key=fit)
print(f"Best Rule: If Gene_{best[0]+1} > {best[1]} -> Diseased")
print(f"Accuracy: {fit(best) * 100:.1f}%")
