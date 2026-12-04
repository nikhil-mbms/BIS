import numpy as np

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

rng = np.random.default_rng(186)

# 1. Define the problem: minimize Rastrigin f(x, y) = 20 + sum(x^2 - 10 cos(2 pi x))
def fitness(P):
    # P has shape (rows, cols, 2); every cell is evaluated simultaneously
    return 20 + np.sum(P ** 2 - 10 * np.cos(2 * np.pi * P), axis=-1)

# 2. Parameters
ROWS, COLS = 10, 10        # grid of cells
ITERATIONS = 100
LOW, HIGH = -5.12, 5.12
STEP = 0.5                 # mutation / exploration step
NEIGHBOURS = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]  # Moore neighbourhood

# 3. Initialize cells (each cell holds one candidate solution)
cells = rng.uniform(LOW, HIGH, size=(ROWS, COLS, 2))
fit = fitness(cells)

best_idx = np.unravel_index(np.argmin(fit), fit.shape)
best_pos, best_fit = cells[best_idx].copy(), fit[best_idx]

for it in range(1, ITERATIONS + 1):
    # 5. Synchronous update: all cells look at neighbours at the same time
    nb_fit = np.stack([np.roll(fit, shift, axis=(0, 1)) for shift in NEIGHBOURS])
    nb_pos = np.stack([np.roll(cells, shift, axis=(0, 1)) for shift in NEIGHBOURS])  # toroidal grid
    k = np.argmin(nb_fit, axis=0)
    best_nb_pos = np.take_along_axis(nb_pos, k[None, :, :, None], axis=0)[0]
    best_nb_fit = np.take_along_axis(nb_fit, k[None, :, :], axis=0)[0]

    # Rule: move towards the best neighbour with random perturbation (decaying step)
    scale = STEP * (1 - it / ITERATIONS) + 0.01
    r = rng.random((ROWS, COLS, 1))
    candidate = cells + r * (best_nb_pos - cells) + rng.normal(0, scale, cells.shape)
    candidate = np.clip(candidate, LOW, HIGH)
    cand_fit = fitness(candidate)

    # Cell accepts the new state only if it improves
    better = cand_fit < fit
    cells[better] = candidate[better]
    fit[better] = cand_fit[better]

    idx = np.unravel_index(np.argmin(fit), fit.shape)
    if fit[idx] < best_fit:
        best_fit, best_pos = fit[idx], cells[idx].copy()
    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | Best fitness so far = {best_fit:.8f}")

# 7. Output
print("\n--- Best Solution ---")
print("Position =", np.round(best_pos, 6))
print(f"Minimum value = {best_fit:.8f}")
