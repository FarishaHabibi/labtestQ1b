import streamlit as st
import random

# =========================
# FIXED PARAMETERS (as required)
# =========================
POP_SIZE = 300
CHROM_LEN = 80
GENERATIONS = 50
TARGET_ONES = 40
MAX_FITNESS = 80

# =========================
# BASIC GA FUNCTIONS
# =========================
def make_chromosome():
    return [random.randint(0, 1) for _ in range(CHROM_LEN)]

def ones_count(chrom):
    return sum(chrom)

def fitness(chrom):
    # Best when number of ones == 40
    dist = abs(ones_count(chrom) - TARGET_ONES)
    score = MAX_FITNESS - dist  # dist=0 -> 80 (best)
    return max(0, score)

def tournament_selection(pop, k=3):
    # Pick k random solutions, take the best
    candidates = random.sample(pop, k)
    return max(candidates, key=fitness)

def one_point_crossover(p1, p2):
    point = random.randint(1, CHROM_LEN - 2)
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    return child1, child2

def mutate(chrom, mutation_rate=0.01):
    for i in range(CHROM_LEN):
        if random.random() < mutation_rate:
            chrom[i] = 1 - chrom[i]  # flip bit
    return chrom

# =========================
# STREAMLIT UI
# =========================
st.title("Question 1(b) - Genetic Algorithm Bit Pattern Generator")

st.write("**Fixed Parameters:**")
st.write(f"- Population Size = {POP_SIZE}")
st.write(f"- Chromosome Length = {CHROM_LEN}")
st.write(f"- Generations = {GENERATIONS}")
st.write(f"- Fitness peak at Ones = {TARGET_ONES}")
st.write(f"- Max Fitness = {MAX_FITNESS}")

if st.button("Run GA"):
    # 1) Initialize population
    population = [make_chromosome() for _ in range(POP_SIZE)]

    best_history = []
    avg_history = []

    # 2) Repeat for 50 generations
    for gen in range(GENERATIONS):

        # ELITISM: keep best 1
        elite = max(population, key=fitness)

        new_population = [elite]

        # Create rest of population
        while len(new_population) < POP_SIZE:
            parent1 = tournament_selection(population)
            parent2 = tournament_selection(population)

            child1, child2 = one_point_crossover(parent1, parent2)

            child1 = mutate(child1, mutation_rate=0.01)
            child2 = mutate(child2, mutation_rate=0.01)

            new_population.append(child1)
            if len(new_population) < POP_SIZE:
                new_population.append(child2)

        population = new_population

        # Track best + average fitness
        best = max(population, key=fitness)
        best_fit = fitness(best)
        avg_fit = sum(fitness(x) for x in population) / POP_SIZE

        best_history.append(best_fit)
        avg_history.append(avg_fit)

    # 3) Show final best chromosome
    best_final = max(population, key=fitness)
    st.subheader("Best Final Chromosome")
    st.code("".join(map(str, best_final)))
    st.write("✅ Ones count:", ones_count(best_final))
    st.write("✅ Fitness:", fitness(best_final))

    # 4) Show graph
    st.subheader("Fitness Graph")
    st.line_chart({"best_fitness": best_history, "avg_fitness": avg_history})
