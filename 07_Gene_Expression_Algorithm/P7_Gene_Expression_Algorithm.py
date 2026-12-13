import random

random.seed(42)  # Reproducible output

n, T = 10, 50
pc, pm = 0.7, 0.2
pop = [[random.uniform(-10,10) for _ in range(4)]
       for _ in range(n)]
def express(chrom):
    return sum(chrom)/len(chrom)
for _ in range(T):
    pop.sort(key=lambda c: express(c)**2)
    next_gen = [pop[0][:]]
    while len(next_gen) < n:
        p1 = min(random.sample(pop,3), key=lambda c: express(c)**2)
        p2 = min(random.sample(pop,3), key=lambda c: express(c)**2)
        if random.random() < pc:
            pt = random.randint(1,3)
            child = p1[:pt] + p2[pt:]
        else:
            child = p1[:]
        for g in range(4):
            if random.random() < pm:
                child[g] = max(-10, min(10, child[g]
                                       + random.uniform(-1.0,1.0)))
        next_gen.append(child)
    pop = next_gen
best_x = express(min(pop, key=lambda c: express(c)**2))
print("Best Solution:", best_x)
print("Minimum Value:", best_x*best_x)
