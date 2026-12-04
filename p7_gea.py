import random

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: minimize f(x, y) = (x - 1)^2 + (y + 2)^2 + 3  on [-5, 5]
LOW, HIGH = -5.0, 5.0
def f(x, y):
    return (x - 1) ** 2 + (y + 2) ** 2 + 3

# 2. Parameters
NUM_GENES = 2                # one gene per variable
GENE_LEN = 8                 # symbols (digits 0-9) per gene
CHROM_LEN = NUM_GENES * GENE_LEN
POP_SIZE = 40
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05
GENERATIONS = 100

# 8. Gene expression: translate a digit chromosome (genotype) into real values (phenotype)
def express(chrom):
    values = []
    for g in range(NUM_GENES):
        gene = chrom[g * GENE_LEN:(g + 1) * GENE_LEN]
        frac = sum(d / 10 ** (i + 1) for i, d in enumerate(gene))   # 0.d1d2d3...
        values.append(LOW + frac * (HIGH - LOW))
    return values

def fitness(chrom):
    x, y = express(chrom)
    return f(x, y)

# 3. Initial population of random genetic sequences
population = [[random.randint(0, 9) for _ in range(CHROM_LEN)] for _ in range(POP_SIZE)]

def select(pop, fits):
    # Roulette wheel on inverse fitness (minimization)
    weights = [1.0 / (1e-9 + ft) for ft in fits]
    return random.choices(pop, weights=weights)[0][:]

best_chrom, best_fit = None, float("inf")
for gen in range(1, GENERATIONS + 1):
    # 4. Evaluate
    fits = [fitness(c) for c in population]
    i = min(range(POP_SIZE), key=lambda k: fits[k])
    if fits[i] < best_fit:
        best_fit, best_chrom = fits[i], population[i][:]

    new_pop = [best_chrom[:]]            # elitism
    while len(new_pop) < POP_SIZE:
        # 5. Selection
        p1, p2 = select(population, fits), select(population, fits)
        # 6. Crossover (one-point)
        if random.random() < CROSSOVER_RATE:
            cp = random.randint(1, CHROM_LEN - 1)
            c1, c2 = p1[:cp] + p2[cp:], p2[:cp] + p1[cp:]
        else:
            c1, c2 = p1, p2
        # 7. Mutation (replace a symbol with a random digit)
        for c in (c1, c2):
            for k in range(CHROM_LEN):
                if random.random() < MUTATION_RATE:
                    c[k] = random.randint(0, 9)
            if len(new_pop) < POP_SIZE:
                new_pop.append(c)
    population = new_pop

    if gen % 10 == 0 or gen == 1:
        x, y = express(best_chrom)
        print(f"Generation {gen:3d} | Best f = {best_fit:.8f} at (x, y) = ({x:.5f}, {y:.5f})")

# 10. Output
x, y = express(best_chrom)
print("\n--- Best Solution ---")
print("Best chromosome :", "".join(map(str, best_chrom)))
print(f"Decoded (x, y)  : ({x:.6f}, {y:.6f})")
print(f"Minimum value   : {best_fit:.8f}")
