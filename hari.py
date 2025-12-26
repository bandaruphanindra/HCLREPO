import random
import numpy as np

# Define the objective function to maximize
def objective_function(x):
    return -x**2 + 4*x - 4

# Define the genetic algorithm
def genetic_algorithm(population_size, generations, crossover_rate, mutation_rate):
    # Initialize a random population
    population = np.random.uniform(low=-5, high=5, size=(population_size,))

    for generation in range(generations):
        # Evaluate the fitness of each individual in the population
        fitness = [objective_function(x) for x in population]

        # Select individuals for reproduction (using tournament selection)
        selected_indices = random.sample(range(population_size), k=int(0.5 * population_size))
        selected_population = [population[i] for i in selected_indices]

        # Crossover (combine pairs of individuals)
        new_population = []
        for i in range(0, len(selected_population), 2):
            parent1, parent2 = selected_population[i], selected_population[i + 1]
            crossover_point = random.randint(0, len(parent1))
            child1 = np.concatenate((parent1[:crossover_point], parent2[crossover_point:]))
            child2 = np.concatenate((parent2[:crossover_point], parent1[crossover_point:]))
            new_population.extend([child1, child2])

        # Mutation (randomly perturb some individuals)
        for i in range(population_size):
            if random.random() < mutation_rate:
                mutation_amount = np.random.uniform(low=-0.5, high=0.5)
                new_population[i] += mutation_amount

        # Replace the old population with the new one
        population = np.array(new_population)

    # Find the individual with the highest fitness in the final population
    best_index = np.argmax([objective_function(x) for x in population])
    best_solution = population[best_index]

    return best_solution, objective_function(best_solution)

# Set parameters
population_size = 50
generations = 100
crossover_rate = 0.8
mutation_rate = 0.1

# Run the genetic algorithm
best_solution, best_fitness = genetic_algorithm(population_size, generations, crossover_rate, mutation_rate)

print(f"Best solution: {best_solution}")
print(f"Best fitness: {best_fitness}")
