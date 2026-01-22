import random
import math

def dist(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def total_path(route, cities):
    return sum(dist(cities[route[i]], cities[route[(i+1)%len(route)]])
               for i in range(len(route)))

def simulated_annealing(cities, cooling="exp"):
    n = len(cities)
    route = list(range(n))
    random.shuffle(route)
    best = route[:]

    T = 1000
    alpha = 0.995
    beta = 0.1

    for _ in range(5000):
        i, j = sorted(random.sample(range(n), 2))
        new_route = route[:]
        new_route[i:j] = reversed(new_route[i:j])

        delta = total_path(new_route, cities) - total_path(route, cities)

        if delta < 0 or random.random() < math.exp(-delta / T):
            route = new_route
            if total_path(route, cities) < total_path(best, cities):
                best = route

        if cooling == "exp":
            T *= alpha
        else:
            T -= beta

        if T < 1e-3:
            break

    return best


cities = [(random.randint(0,1000), random.randint(0,1000)) for _ in range(20)]
best_route = simulated_annealing(cities)
print("Best TSP Distance:", total_path(best_route, cities))
