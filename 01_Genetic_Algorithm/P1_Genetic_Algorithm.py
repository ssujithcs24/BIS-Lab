import random

random.seed(42)  # Reproducible output

def fitness(x):
    return x * x

population = [1, 5, 8, 12, 15, 20, 25, 30]
for generation in range(10):
    population.sort(key=fitness, reverse=True)
    parent1 = population[0]
    parent2 = population[1]
    child1 = (parent1 + parent2) // 2
    if random.random() < 0.2:
        child1 += random.randint(-2, 2)
    child2 = (parent1 + parent2) // 2
    if random.random() < 0.2:
        child2 += random.randint(-2, 2)
    population = population[:6] + [child1, child2]
best = max(population, key=fitness)
print("Best Solution:", best)
print("Maximum Value:", fitness(best))
