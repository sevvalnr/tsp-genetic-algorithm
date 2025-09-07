import matplotlib.pyplot as plt
from deap import algorithms
from tsp import TSP
from ga import create_ga_toolbox
from deap import tools

# Veri yükle
tsp = TSP("../data/cities.csv")
toolbox = create_ga_toolbox(tsp)

# Parametreler
population = toolbox.population(n=100)
NGEN, CXPB, MUTPB = 200, 0.7, 0.2

# Evrimsel döngü
result, logbook = algorithms.eaSimple(population, toolbox, cxpb=CXPB, mutpb=MUTPB,
                                      ngen=NGEN, verbose=True)

best = tools.selBest(result, 1)[0]
print("En iyi mesafe:", tsp.distance(best)) 

# Görselleştir
best_coords = [tsp.cities[i] for i in best] + [tsp.cities[best[0]]]
xs, ys = zip(*best_coords)

plt.figure(figsize=(6, 6))
plt.plot(xs, ys, "o-", color="blue")
plt.title(f"Best Path | Distance: {tsp.distance(best):.2f}")
plt.savefig("../results/best_path.png")
plt.show()
