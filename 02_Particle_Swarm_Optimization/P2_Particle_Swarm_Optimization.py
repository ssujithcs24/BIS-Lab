import random

random.seed(42)  # Reproducible output

n = 10
pos = [random.uniform(-10, 10) for _ in range(n)]
vel = [random.uniform(-1, 1) for _ in range(n)]
f = lambda x: (x - 3) ** 2
pbest = pos.copy()
gbest = min(pbest, key=f)
for _ in range(50):
    for i in range(n):
        r1, r2 = random.random(), random.random()
        vel[i] = (0.5 * vel[i] + 1.5 * r1 * (pbest[i] - pos[i])
                  + 1.5 * r2 * (gbest - pos[i]))
        pos[i] = max(-10, min(10, pos[i] + vel[i]))
        if f(pos[i]) < f(pbest[i]):
            pbest[i] = pos[i]
    gbest = min(pbest, key=f)
print("Best Solution:", gbest)
print("Min Value:", f(gbest))
