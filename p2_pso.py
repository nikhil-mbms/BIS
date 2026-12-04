import random

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: minimize the Sphere function f(x, y) = x^2 + y^2
def fitness(pos):
    return sum(p * p for p in pos)

# 2. Parameters
NUM_PARTICLES = 30
DIM = 2
W, C1, C2 = 0.7, 1.5, 1.5        # inertia, cognitive, social
ITERATIONS = 100
LOW, HIGH = -10.0, 10.0

# 3. Initialize particles
pos = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(NUM_PARTICLES)]
vel = [[random.uniform(-1, 1) for _ in range(DIM)] for _ in range(NUM_PARTICLES)]
pbest = [p[:] for p in pos]
pbest_fit = [fitness(p) for p in pos]
g = min(range(NUM_PARTICLES), key=lambda i: pbest_fit[i])
gbest, gbest_fit = pbest[g][:], pbest_fit[g]

for it in range(1, ITERATIONS + 1):
    for i in range(NUM_PARTICLES):
        for d in range(DIM):
            r1, r2 = random.random(), random.random()
            # 5. Update velocity and position
            vel[i][d] = (W * vel[i][d]
                         + C1 * r1 * (pbest[i][d] - pos[i][d])
                         + C2 * r2 * (gbest[d] - pos[i][d]))
            pos[i][d] = max(LOW, min(HIGH, pos[i][d] + vel[i][d]))
        # 4. Evaluate fitness
        fit = fitness(pos[i])
        if fit < pbest_fit[i]:
            pbest[i], pbest_fit[i] = pos[i][:], fit
            if fit < gbest_fit:
                gbest, gbest_fit = pos[i][:], fit
    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | Global best fitness = {gbest_fit:.10f}")

# 7. Output best solution
print("\n--- Best Solution ---")
print(f"Position = ({gbest[0]:.8f}, {gbest[1]:.8f})")
print(f"Minimum value = {gbest_fit:.10f}")
