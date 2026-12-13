import random

random.seed(42)  # Reproducible output

n, T = 10, 50
wolves = [random.uniform(-10, 10) for _ in range(n)]
best = min(wolves, key=lambda x: x*x)
for t in range(T):
    wolves.sort(key=lambda x: x*x)
    alpha, beta, delta = wolves[0], wolves[1], wolves[2]
    a = 2 - 2*(t/T)
    for i in range(n):
        X1 = alpha - (2*a*random.random()-a) * abs(
            2*random.random()*alpha-wolves[i])
        X2 = beta - (2*a*random.random()-a) * abs(
            2*random.random()*beta-wolves[i])
        X3 = delta - (2*a*random.random()-a) * abs(
            2*random.random()*delta-wolves[i])
        new_pos = (X1+X2+X3)/3.0
        wolves[i] = max(-10, min(10, new_pos))
    current = min(wolves, key=lambda x: x*x)
    if current*current < best*best:
        best = current
print("Best Solution:", best)
print("Minimum Value:", best*best)
