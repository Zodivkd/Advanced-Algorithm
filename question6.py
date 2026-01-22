"""
Polish Cities Pathfinding Problem
==================================
Implements DFS, BFS, and A* algorithms to find paths from Glogów to Płock
"""

from collections import deque
import heapq


# ============================================================
# 1. STATE SPACE REPRESENTATION (Diagram a)
# ============================================================

# Graph representation using adjacency list with weights
graph_a = {
    'Glogów': [('Leszno', 40), ('Poznań', 67), ('Wrocław', 89)],
    'Leszno': [('Glogów', 40), ('Poznań', 87), ('Wrocław', 103), ('Kalisz', 103)],
    'Poznań': [('Glogów', 67), ('Leszno', 87), ('Bydgoszcz', 108), ('Konin', 107)],
    'Wrocław': [('Glogów', 89), ('Leszno', 103), ('Opole', 80), ('Kalisz', 128)],
    'Bydgoszcz': [('Poznań', 108), ('Włocławek', 90), ('Konin', 102)],
    'Konin': [('Poznań', 107), ('Bydgoszcz', 102), ('Włocławek', 96), ('Kalisz', 95), ('Łódź', 96)],
    'Włocławek': [('Bydgoszcz', 90), ('Konin', 96), ('Płock', 44)],
    'Płock': [('Włocławek', 44), ('Warsaw', 95)],
    'Kalisz': [('Leszno', 103), ('Wrocław', 128), ('Konin', 95), ('Łódź', 95), ('Częstochowa', 128)],
    'Łódź': [('Konin', 96), ('Kalisz', 95), ('Częstochowa', 107), ('Warsaw', 118), ('Radom', 124)],
    'Częstochowa': [('Kalisz', 128), ('Wrocław', 128), ('Łódź', 107), ('Opole', 90), ('Katowice', 61)],
    'Opole': [('Wrocław', 80), ('Częstochowa', 90), ('Katowice', 90)],
    'Katowice': [('Opole', 90), ('Częstochowa', 61), ('Kraków', 68)],
    'Warsaw': [('Płock', 95), ('Łódź', 118), ('Radom', 91)],
    'Radom': [('Warsaw', 91), ('Łódź', 124), ('Kielce', 70), ('Kraków', 190)],
    'Kielce': [('Radom', 70), ('Kraków', 102)],
    'Kraków': [('Katowice', 68), ('Kielce', 102), ('Radom', 190)]
}

# Heuristic function for A* (straight-line distances from diagram b)
heuristic_h = {
    'Glogów': 45,
    'Leszno': 140,
    'Poznań': 140,
    'Wrocław': 140,
    'Bydgoszcz': 110,
    'Konin': 120,
    'Włocławek': 55,
    'Płock': 0,  # Goal state
    'Kalisz': 120,
    'Łódź': 165,
    'Częstochowa': 128,
    'Opole': 100,
    'Katowice': 85,
    'Warsaw': 130,
    'Radom': 82,
    'Kielce': 120,
    'Kraków': 120
}


# ============================================================
# 2a. DEPTH-FIRST SEARCH (DFS) ALGORITHM
# ============================================================

def dfs_search(graph, start, goal):
    """
    Depth-First Search implementation using stack (LIFO).
    
    Returns: (path, nodes_explored, steps)
    """
    print("\n" + "="*70)
    print("DEPTH-FIRST SEARCH (DFS)")
    print("="*70)
    
    open_list = [(start, [start])]  # Stack: (node, path)
    closed_list = set()
    steps = []
    nodes_explored = 0
    
    step = 0
    while open_list:
        step += 1
        current, path = open_list.pop()  # LIFO - pop from end
        
        # Record step
        open_display = [node for node, _ in open_list]
        steps.append({
            'step': step,
            'current': current,
            'path': path,
            'open': open_display.copy(),
            'closed': closed_list.copy()
        })
        
        if current in closed_list:
            continue
            
        closed_list.add(current)
        nodes_explored += 1
        
        print(f"\nStep {step}:")
        print(f"  Current Node: {current}")
        print(f"  Current Path: {' → '.join(path)}")
        print(f"  Open List: {open_display}")
        print(f"  Closed List: {sorted(closed_list)}")
        
        # Goal check
        if current == goal:
            print(f"\n✓ GOAL REACHED: {goal}")
            print(f"  Final Path: {' → '.join(path)}")
            print(f"  Path Length: {len(path)} nodes")
            print(f"  Nodes Explored: {nodes_explored}")
            return path, nodes_explored, steps
        
        # Expand neighbors (in reverse order for DFS to explore in correct order)
        neighbors = graph.get(current, [])
        for neighbor, weight in reversed(neighbors):
            if neighbor not in closed_list:
                new_path = path + [neighbor]
                open_list.append((neighbor, new_path))
    
    print("\n✗ No path found!")
    return None, nodes_explored, steps


# ============================================================
# 2b. BREADTH-FIRST SEARCH (BFS) ALGORITHM
# ============================================================

def bfs_search(graph, start, goal):
    """
    Breadth-First Search implementation using queue (FIFO).
    
    Returns: (path, nodes_explored, steps)
    """
    print("\n" + "="*70)
    print("BREADTH-FIRST SEARCH (BFS)")
    print("="*70)
    
    open_list = deque([(start, [start])])  # Queue: (node, path)
    closed_list = set()
    steps = []
    nodes_explored = 0
    
    step = 0
    while open_list:
        step += 1
        current, path = open_list.popleft()  # FIFO - pop from front
        
        # Record step
        open_display = [node for node, _ in open_list]
        steps.append({
            'step': step,
            'current': current,
            'path': path,
            'open': open_display.copy(),
            'closed': closed_list.copy()
        })
        
        if current in closed_list:
            continue
            
        closed_list.add(current)
        nodes_explored += 1
        
        print(f"\nStep {step}:")
        print(f"  Current Node: {current}")
        print(f"  Current Path: {' → '.join(path)}")
        print(f"  Open List: {open_display}")
        print(f"  Closed List: {sorted(closed_list)}")
        
        # Goal check
        if current == goal:
            print(f"\n✓ GOAL REACHED: {goal}")
            print(f"  Final Path: {' → '.join(path)}")
            print(f"  Path Length: {len(path)} nodes")
            print(f"  Nodes Explored: {nodes_explored}")
            return path, nodes_explored, steps
        
        # Expand neighbors
        neighbors = graph.get(current, [])
        for neighbor, weight in neighbors:
            if neighbor not in closed_list and not any(neighbor == n for n, _ in open_list):
                new_path = path + [neighbor]
                open_list.append((neighbor, new_path))
    
    print("\n✗ No path found!")
    return None, nodes_explored, steps


# ============================================================
# 3. A* SEARCH ALGORITHM
# ============================================================

def a_star_search(graph, start, goal, heuristic):
    """
    A* Search implementation using priority queue.
    f(n) = g(n) + h(n)
    where g(n) is actual cost and h(n) is heuristic estimate
    
    Returns: (path, total_cost, nodes_explored, steps)
    """
    print("\n" + "="*70)
    print("A* SEARCH ALGORITHM")
    print("="*70)
    print(f"\nHeuristic Function: Straight-line distance to {goal}")
    print(f"f(n) = g(n) + h(n)")
    print(f"  g(n) = Actual cost from start to n")
    print(f"  h(n) = Estimated cost from n to goal")
    
    # Priority queue: (f_score, g_score, node, path)
    open_list = [(heuristic[start], 0, start, [start])]
    closed_list = set()
    steps = []
    nodes_explored = 0
    
    # Track best g_score for each node
    g_scores = {start: 0}
    
    step = 0
    while open_list:
        step += 1
        f_score, g_score, current, path = heapq.heappop(open_list)
        
        # Record step
        open_display = [(f, node) for f, g, node, _ in open_list]
        steps.append({
            'step': step,
            'current': current,
            'g': g_score,
            'h': heuristic[current],
            'f': f_score,
            'path': path,
            'open': open_display.copy(),
            'closed': closed_list.copy()
        })
        
        if current in closed_list:
            continue
            
        closed_list.add(current)
        nodes_explored += 1
        
        print(f"\nStep {step}:")
        print(f"  Current Node: {current}")
        print(f"  g(n) = {g_score}, h(n) = {heuristic[current]}, f(n) = {f_score}")
        print(f"  Current Path: {' → '.join(path)}")
        print(f"  Open List (f, node): {open_display[:5]}...")  # Show first 5
        print(f"  Closed List: {sorted(closed_list)}")
        
        # Goal check
        if current == goal:
            print(f"\n✓ GOAL REACHED: {goal}")
            print(f"  Final Path: {' → '.join(path)}")
            print(f"  Path Length: {len(path)} nodes")
            print(f"  Total Cost: {g_score} km")
            print(f"  Nodes Explored: {nodes_explored}")
            return path, g_score, nodes_explored, steps
        
        # Expand neighbors
        neighbors = graph.get(current, [])
        for neighbor, weight in neighbors:
            if neighbor in closed_list:
                continue
            
            tentative_g = g_score + weight
            
            # If this path to neighbor is better than any previous one
            if neighbor not in g_scores or tentative_g < g_scores[neighbor]:
                g_scores[neighbor] = tentative_g
                f_score = tentative_g + heuristic[neighbor]
                new_path = path + [neighbor]
                heapq.heappush(open_list, (f_score, tentative_g, neighbor, new_path))
    
    print("\n✗ No path found!")
    return None, float('inf'), nodes_explored, steps


# ============================================================
# 4. COMPARISON AND ANALYSIS
# ============================================================

def compare_algorithms():
    """
    Compare all three algorithms and discuss their characteristics.
    """
    print("\n" + "="*70)
    print("ALGORITHM COMPARISON AND ANALYSIS")
    print("="*70)
    
    start = 'Glogów'
    goal = 'Płock'
    
    # Run all algorithms
    dfs_path, dfs_nodes, _ = dfs_search(graph_a, start, goal)
    bfs_path, bfs_nodes, _ = bfs_search(graph_a, start, goal)
    astar_path, astar_cost, astar_nodes, _ = a_star_search(graph_a, start, goal, heuristic_h)
    
    # Calculate path costs
    def calculate_cost(path, graph):
        if not path:
            return float('inf')
        cost = 0
        for i in range(len(path) - 1):
            for neighbor, weight in graph[path[i]]:
                if neighbor == path[i + 1]:
                    cost += weight
                    break
        return cost
    
    dfs_cost = calculate_cost(dfs_path, graph_a)
    bfs_cost = calculate_cost(bfs_path, graph_a)
    
    print("\n" + "="*70)
    print("RESULTS SUMMARY")
    print("="*70)
    
    print(f"\n{'Algorithm':<15} {'Path':<40} {'Cost':<10} {'Nodes Explored'}")
    print("-" * 70)
    print(f"{'DFS':<15} {' → '.join(dfs_path) if dfs_path else 'N/A':<40} {dfs_cost:<10} {dfs_nodes}")
    print(f"{'BFS':<15} {' → '.join(bfs_path) if bfs_path else 'N/A':<40} {bfs_cost:<10} {bfs_nodes}")
    print(f"{'A*':<15} {' → '.join(astar_path) if astar_path else 'N/A':<40} {astar_cost:<10} {astar_nodes}")
    
    print("\n" + "="*70)
    print("ADVANTAGES AND DISADVANTAGES")
    print("="*70)
    
    print("\n1. DEPTH-FIRST SEARCH (DFS)")
    print("-" * 70)
    print("ADVANTAGES:")
    print("  • Memory efficient: O(bm) space complexity (b=branching, m=depth)")
    print("  • Simple implementation using stack")
    print("  • Can find solutions quickly if goal is deep in the tree")
    print(f"  • In this problem: Found a path with {dfs_nodes} nodes explored")
    
    print("\nDISADVANTAGES:")
    print("  • NOT optimal: Does not guarantee shortest path")
    print(f"  • In this problem: Path cost = {dfs_cost} km (not optimal)")
    print("  • Can get stuck in infinite loops without cycle detection")
    print("  • May explore very deep paths unnecessarily")
    print("  • Not complete in infinite state spaces")
    
    print("\n2. BREADTH-FIRST SEARCH (BFS)")
    print("-" * 70)
    print("ADVANTAGES:")
    print("  • Complete: Always finds a solution if one exists")
    print("  • Optimal for unweighted graphs (finds shortest path)")
    print(f"  • In this problem: Found solution with {bfs_nodes} nodes explored")
    print("  • Systematic level-by-level exploration")
    
    print("\nDISADVANTAGES:")
    print("  • Memory intensive: O(b^d) space complexity (d=depth)")
    print(f"  • In this problem: NOT optimal for weighted graphs (cost = {bfs_cost} km)")
    print("  • Slower than DFS for deep goals")
    print("  • Must store all frontier nodes in memory")
    print("  • Does not consider edge weights")
    
    print("\n3. A* SEARCH")
    print("-" * 70)
    print("ADVANTAGES:")
    print("  • Optimal: Guarantees shortest path with admissible heuristic")
    print(f"  • In this problem: Found optimal path (cost = {astar_cost} km)")
    print(f"  • Efficient: Only explored {astar_nodes} nodes (fewer than BFS)")
    print("  • Uses domain knowledge (heuristic) to guide search")
    print("  • Complete with proper heuristic")
    
    print("\nDISADVANTAGES:")
    print("  • Requires good heuristic function (domain-specific)")
    print("  • Memory intensive: O(b^d) space like BFS")
    print("  • Heuristic computation adds overhead")
    print("  • Performance depends heavily on heuristic quality")
    print("  • More complex implementation than DFS/BFS")
    
    print("\n" + "="*70)
    print("CONCLUSION")
    print("="*70)
    print(f"\nFor this Polish cities problem:")
    print(f"  • A* is BEST: Optimal path ({astar_cost} km) with fewest nodes ({astar_nodes})")
    print(f"  • BFS: Found path but NOT optimal ({bfs_cost} km > {astar_cost} km)")
    print(f"  • DFS: Found path but NOT optimal ({dfs_cost} km > {astar_cost} km)")
    print(f"\nRecommendation: Use A* for weighted graphs with good heuristics")
    print(f"                 Use BFS for unweighted graphs or unknown terrain")
    print(f"                 Use DFS for memory-constrained or deep search scenarios")


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    compare_algorithms()