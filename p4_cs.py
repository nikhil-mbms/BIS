import random
import math

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: minimize the Sphere function in 3 dimensions
def fitness(x):
    return sum(v * v for v in x)

# 2. Parameters
NUM_NESTS = 25
DIM = 3
PA = 0.25            # probability of discovery
ITERATIONS = 200
LOW, HIGH = -5.0, 5.0
BETA = 1.5
ALPHA_STEP = 0.01

def levy_step():
    """Levy flight step using Mantegna's algorithm."""
    sigma = (math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2)
             / (math.gamma((1 + BETA) / 2) * BETA * 2 ** ((BETA - 1) / 2))) ** (1 / BETA)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / BETA)

def clip(x):
    return [max(LOW, min(HIGH, v)) for v in x]

# 3. Initialize nests
nests = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(NUM_NESTS)]
fits = [fitness(n) for n in nests]
b = min(range(NUM_NESTS), key=lambda i: fits[i])
best, best_fit = nests[b][:], fits[b]

for it in range(1, ITERATIONS + 1):
    # 5. New solutions via Levy flights
    for i in range(NUM_NESTS):
        new = clip([nests[i][d] + ALPHA_STEP * levy_step() * (nests[i][d] - best[d])
                    + 0.01 * levy_step() for d in range(DIM)])
        nf = fitness(new)
        if nf < fits[i]:
            nests[i], fits[i] = new, nf
    # 6. Abandon a fraction PA of the worst nests
    order = sorted(range(NUM_NESTS), key=lambda i: fits[i], reverse=True)
    for i in order[:int(PA * NUM_NESTS)]:
        nests[i] = [random.uniform(LOW, HIGH) for _ in range(DIM)]
        fits[i] = fitness(nests[i])
    # Track best
    b = min(range(NUM_NESTS), key=lambda i: fits[i])
    if fits[b] < best_fit:
        best, best_fit = nests[b][:], fits[b]
    if it % 20 == 0 or it == 1:
        print(f"Iteration {it:3d} | Best fitness so far = {best_fit:.10f}")

# 8. Output
print("\n--- Best Solution ---")
print("Position =", [round(v, 6) for v in best])
print(f"Minimum value = {best_fit:.10f}")
