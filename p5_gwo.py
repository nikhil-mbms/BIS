import random

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: minimize the Sphere function in 5 dimensions
def fitness(x):
    return sum(v * v for v in x)

# 2. Parameters
NUM_WOLVES = 30
DIM = 5
ITERATIONS = 100
LOW, HIGH = -10.0, 10.0

# 3. Initialize population
wolves = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(NUM_WOLVES)]

alpha = beta = delta = None
alpha_f = beta_f = delta_f = float("inf")

for t in range(ITERATIONS):
    # 4. Evaluate fitness and identify alpha, beta, delta
    for w in wolves:
        fit = fitness(w)
        if fit < alpha_f:
            delta, delta_f = beta, beta_f
            beta, beta_f = alpha, alpha_f
            alpha, alpha_f = w[:], fit
        elif fit < beta_f:
            delta, delta_f = beta, beta_f
            beta, beta_f = w[:], fit
        elif fit < delta_f:
            delta, delta_f = w[:], fit

    a = 2 - 2 * t / ITERATIONS          # decreases linearly from 2 to 0

    # 5. Update positions based on alpha, beta, delta
    for i in range(NUM_WOLVES):
        for d in range(DIM):
            X = []
            for leader in (alpha, beta, delta):
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[d] - wolves[i][d])
                X.append(leader[d] - A * D)
            wolves[i][d] = max(LOW, min(HIGH, sum(X) / 3))

    if (t + 1) % 10 == 0 or t == 0:
        print(f"Iteration {t + 1:3d} | Alpha fitness = {alpha_f:.4e}")

# 7. Output
print("\n--- Best Solution ---")
print("Alpha position =", [f"{v:.4e}" for v in alpha])
print(f"Minimum value = {alpha_f:.4e}")
