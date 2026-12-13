import random

random.seed(42)  # Reproducible output

clashes = [(0, 1), (1, 2), (2, 3)]
pop = [[random.randint(0, 2) for _ in range(4)] for _ in range(10)]

def penalty(s):
    return sum(10 for a, b in clashes if s[a] == s[b]) + sum(1 for a, b in clashes if abs(s[a] - s[b]) == 1)

for _ in range(50):
    pop.sort(key=penalty)
    next_pop = pop[:2]
    while len(next_pop) < 10:
        p1, p2 = random.sample(pop[:5], 2)
        child = p1[:2] + p2[2:]
        if random.random() < 0.2:
            child[random.randint(0, 3)] = random.randint(0, 2)
        next_pop.append(child)
    pop = next_pop

best = min(pop, key=penalty)
print("Best Schedule (Slots):", best)
print("Minimum Penalty:", penalty(best))
