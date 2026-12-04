import random
import math

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)

# 1. Define the problem: maximize f(x) = x*sin(10*pi*x) + 2 on [-1, 2]
LOW, HIGH = -1.0, 2.0
def f(x):
    return x * math.sin(10 * math.pi * x) + 2

# 2. Parameters
POP_SIZE = 50
CHROM_LEN = 22
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.02
GENERATIONS = 100

def decode(chrom):
    value = int("".join(map(str, chrom)), 2)
    return LOW + value * (HIGH - LOW) / (2 ** CHROM_LEN - 1)

# 3. Initial population
population = [[random.randint(0, 1) for _ in range(CHROM_LEN)] for _ in range(POP_SIZE)]

def tournament(pop, fits, k=3):
    idx = random.sample(range(len(pop)), k)
    return pop[max(idx, key=lambda i: fits[i])][:]

best_chrom, best_fit = None, -float("inf")
for gen in range(1, GENERATIONS + 1):
    # 4. Fitness
    fits = [f(decode(c)) for c in population]
    gen_best = max(range(POP_SIZE), key=lambda i: fits[i])
    if fits[gen_best] > best_fit:
        best_fit, best_chrom = fits[gen_best], population[gen_best][:]

    # 5-7. Selection, crossover, mutation (with elitism)
    new_pop = [best_chrom[:]]
    while len(new_pop) < POP_SIZE:
        p1, p2 = tournament(population, fits), tournament(population, fits)
        if random.random() < CROSSOVER_RATE:
            cp = random.randint(1, CHROM_LEN - 1)
            c1, c2 = p1[:cp] + p2[cp:], p2[:cp] + p1[cp:]
        else:
            c1, c2 = p1, p2
        for c in (c1, c2):
            for i in range(CHROM_LEN):
                if random.random() < MUTATION_RATE:
                    c[i] ^= 1
            if len(new_pop) < POP_SIZE:
                new_pop.append(c)
    population = new_pop

    if gen % 10 == 0 or gen == 1:
        print(f"Generation {gen:3d} | Best fitness so far = {best_fit:.6f} at x = {decode(best_chrom):.6f}")

# 9. Output best solution
print("\n--- Best Solution ---")
print(f"x = {decode(best_chrom):.6f}")
print(f"f(x) = {best_fit:.6f}")
