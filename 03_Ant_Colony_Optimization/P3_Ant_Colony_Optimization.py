import random

random.seed(42)  # Reproducible output

dist = [[0,2,9,10,7], [2,0,6,4,3], [9,6,0,8,5],
        [10,4,8,0,6], [7,3,5,6,0]]
n, rho, beta = 5, 0.1, 2
p = [[1.0] * n for _ in range(n)]
best, cost = [], float('inf')
for _ in range(50):
    for _ in range(n):
        t = [random.randrange(n)]
        u = set(range(n)) - set(t)
        while u:
            i = t[-1]
            c = list(u)
            w = [p[i][j] / dist[i][j] ** beta for j in c]
            j = random.choices(c, weights=w)[0]
            t.append(j)
            u.remove(j)
            p[i][j] = p[j][i] = (1-rho)*p[i][j] + rho
        L = sum(dist[t[i]][t[(i+1)%n]] for i in range(n))
        if L < cost:
            best, cost = t[:], L
    for i in range(n):
        a, b = best[i], best[(i+1)%n]
        p[a][b] = p[b][a] = (1-rho)*p[a][b] + rho/cost
print("Best Route:", best + [best[0]])
print("Min Distance:", cost)
