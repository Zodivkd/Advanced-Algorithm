import math

def euclidean(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def geometric_median(points, eps=1e-5):
    x = sum(p[0] for p in points) / len(points)
    y = sum(p[1] for p in points) / len(points)

    while True:
        num_x = num_y = den = 0
        for px, py in points:
            d = euclidean((x, y), (px, py))
            if d == 0:
                continue
            num_x += px / d
            num_y += py / d
            den += 1 / d

        new_x, new_y = num_x / den, num_y / den
        if euclidean((x, y), (new_x, new_y)) < eps:
            break
        x, y = new_x, new_y

    return (x, y)

def total_distance(points, hub):
    return sum(euclidean(hub, p) for p in points)


# Example
sensors = [[0,1],[1,0],[1,2],[2,1]]
hub = geometric_median(sensors)
print("Optimal Hub:", hub)
print("Minimum Distance:", total_distance(sensors, hub))
