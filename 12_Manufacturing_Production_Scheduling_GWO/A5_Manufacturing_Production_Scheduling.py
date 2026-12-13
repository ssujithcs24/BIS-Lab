import random

random.seed(42)  # Reproducible output

jobs = [(3, 2), (2, 4), (4, 1), (1, 3)]
n, T = 10, 50
wolves = [[random.random() for _ in range(4)] for _ in range(n)]

def makespan(pos):
    order = sorted(range(4), key=lambda k: pos[k])
    m1 = m2 = 0
    for j in order:
        m1 += jobs[j][0]
        m2 = max(m1, m2) + jobs[j][1]
    return m2

best = min(wolves, key=makespan)[:]
for t in range(T):
    wolves.sort(key=makespan)
    alpha, beta, delta = wolves[0][:], wolves[1][:], wolves[2][:]
    a = 2 - 2 * (t / T)
    for i in range(n):
        for d in range(4):
            X1 = alpha[d] - (2 * a * random.random() - a) * abs(2 * random.random() * alpha[d] - wolves[i][d])
            X2 = beta[d] - (2 * a * random.random() - a) * abs(2 * random.random() * beta[d] - wolves[i][d])
            X3 = delta[d] - (2 * a * random.random() - a) * abs(2 * random.random() * delta[d] - wolves[i][d])
            wolves[i][d] = max(0, min(1, (X1 + X2 + X3) / 3.0))

    current = min(wolves, key=makespan)
    if makespan(current) < makespan(best):
        best = current[:]

print("Best Job Sequence:", sorted(range(4), key=lambda k: best[k]))
print("Minimum Makespan:", makespan(best))
