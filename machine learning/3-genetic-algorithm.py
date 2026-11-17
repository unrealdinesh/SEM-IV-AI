# Write a program to implement genetic algorithm.

import random

# Objective: Maximize f(x) = x^2 for integer x in range [0, 31]
# Representation: 5-bit binary chromosome (e.g., [1, 1, 1, 1, 1] -> x = 31, f(x) = 961)

CHROMOSOME_LENGTH = 5
POPULATION_SIZE = 6
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05
GENERATIONS = 15


def decode_chromosome(chromosome):
    """Converts a binary list to an integer value x."""
    binary_str = "".join(str(bit) for bit in chromosome)
    return int(binary_str, 2)


def fitness_function(chromosome):
    """Fitness f(x) = x^2."""
    x = decode_chromosome(chromosome)
    return x ** 2


def create_individual():
    """Generates a random binary chromosome."""
    return [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]


def roulette_wheel_selection(population, fitness_scores):
    """Selects one individual based on fitness proportional probability."""
    total_fitness = sum(fitness_scores)
    if total_fitness == 0:
        return random.choice(population)

    pick = random.uniform(0, total_fitness)
    current = 0
    for individual, fitness in zip(population, fitness_scores):
        current += fitness
        if current >= pick:
            return individual
    return population[-1]


def crossover(parent1, parent2):
    """Performs single-point crossover between two parents."""
    if random.random() < CROSSOVER_RATE:
        # Choose a crossover point between 1 and CHROMOSOME_LENGTH - 1
        point = random.randint(1, CHROMOSOME_LENGTH - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2
    return parent1[:], parent2[:]


def mutate(chromosome):
    """Mutates bits with probability MUTATION_RATE."""
    for i in range(len(chromosome)):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]  # Flip bit (0 -> 1, 1 -> 0)
    return chromosome


def genetic_algorithm():
    random.seed(42)

    # 1. Initialize random population
    population = [create_individual() for _ in range(POPULATION_SIZE)]

    print(f"=== Genetic Algorithm to Maximize f(x) = x^2 ===")
    print(f"Population Size: {POPULATION_SIZE}, Chromosome Length: {CHROMOSOME_LENGTH} bits")
    print(f"Theoretical Optimum: x = 31, f(x) = 961\n")
    print(f"{'Gen':<5} | {'Best Chromosome':<16} | {'Best x':<6} | {'Best Fitness':<12} | {'Avg Fitness'}")
    print("-" * 60)

    for gen in range(1, GENERATIONS + 1):
        # 2. Evaluate fitness for each individual
        fitness_scores = [fitness_function(ind) for ind in population]

        best_fitness = max(fitness_scores)
        best_index = fitness_scores.index(best_fitness)
        best_ind = population[best_index]
        best_x = decode_chromosome(best_ind)
        avg_fitness = sum(fitness_scores) / POPULATION_SIZE

        best_chrom_str = "".join(str(b) for b in best_ind)
        print(f"{gen:<5} | {best_chrom_str:<16} | {best_x:<6} | {best_fitness:<12} | {avg_fitness:.2f}")

        # Stop early if optimal solution (31, 961) is found
        if best_fitness == 961:
            print(f"\n[+] Optimal solution reached at Generation {gen}!")
            break

        # 3. Create next generation
        new_population = []

        # Elitism: retain the best individual directly into the new population
        new_population.append(best_ind[:])

        while len(new_population) < POPULATION_SIZE:
            # Selection
            parent1 = roulette_wheel_selection(population, fitness_scores)
            parent2 = roulette_wheel_selection(population, fitness_scores)

            # Crossover
            child1, child2 = crossover(parent1, parent2)

            # Mutation
            new_population.append(mutate(child1))
            if len(new_population) < POPULATION_SIZE:
                new_population.append(mutate(child2))

        population = new_population


if __name__ == "__main__":
    genetic_algorithm()
