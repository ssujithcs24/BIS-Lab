import random

random.seed(42)  # Reproducible output

n, pa = 10, 0.25
nests = [random.uniform(-10, 10) for _ in range(n)]
best = min(nests, key=lambda x: x*x)
for _ in range(50):
    for i in range(n):
        step = random.gauss(0, 1) / (abs(random.gauss(0, 1))
                                    ** (1/1.5) + 0.001)
        new = nests[i] + 0.1 * step * (nests[i]-best)
        new = max(-10, min(10, new))
        if new*new < nests[i]*nests[i]:
            nests[i] = new
    current = min(nests, key=lambda x: x*x)
    if current * current < best * best:
        best = current
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)
    current = min(nests, key=lambda x: x*x)
    if current * current < best * best:
        best = current

print("Best Solution:", best)
print("Minimum Value:", best*best)
