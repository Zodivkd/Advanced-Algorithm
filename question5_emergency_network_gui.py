# ============================================================
# QUESTION 5(A): INTERACTIVE EMERGENCY NETWORK SIMULATOR
# ============================================================

import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ============================================================
# INITIAL SETUP
# ============================================================

class EmergencyNetworkGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Emergency Network Simulator")

        self.graph = nx.Graph()
        self.vulnerable_edges = set()
        self.failed_nodes = set()
        self.pos = {}  # Store node positions

        self.figure, self.ax = plt.subplots(figsize=(7, 6))
        self.canvas = FigureCanvasTkAgg(self.figure, master=root)
        self.canvas.get_tk_widget().pack(side=tk.LEFT)

        self.control_panel()
        self.draw_graph()


# ============================================================
# GUI CONTROL PANEL
# ============================================================

    def control_panel(self):
        panel = tk.Frame(self.root)
        panel.pack(side=tk.RIGHT, fill=tk.Y)

        tk.Label(panel, text="Controls", font=("Arial", 12, "bold")).pack(pady=5)

        tk.Button(panel, text="Add City (Node)", command=self.add_node).pack(fill=tk.X)
        tk.Button(panel, text="Add Road (Edge)", command=self.add_edge).pack(fill=tk.X)
        tk.Button(panel, text="Mark Vulnerable Road", command=self.mark_vulnerable).pack(fill=tk.X)

        tk.Button(panel, text="Show MST", command=self.show_mst).pack(fill=tk.X, pady=5)
        tk.Button(panel, text="Find Reliable Path", command=self.find_reliable_path).pack(fill=tk.X)

        tk.Button(panel, text="Simulate Node Failure", command=self.simulate_failure).pack(fill=tk.X, pady=5)
        tk.Button(panel, text="Optimize Command Tree", command=self.optimize_tree).pack(fill=tk.X)

        tk.Button(panel, text="Graph Coloring (Bonus)", command=self.graph_coloring).pack(fill=tk.X, pady=5)
        tk.Button(panel, text="Reset Graph", command=self.reset_graph).pack(fill=tk.X)


# ============================================================
# GRAPH DRAWING FUNCTION
# ============================================================

    def draw_graph(self, highlight_edges=None, highlight_nodes=None):
        self.ax.clear()
        
        # Update positions only for new nodes
        current_nodes = set(self.graph.nodes())
        existing_nodes = set(self.pos.keys())
        
        # Remove positions for deleted nodes
        for node in existing_nodes - current_nodes:
            del self.pos[node]
        
        # Add positions for new nodes
        new_nodes = current_nodes - existing_nodes
        if new_nodes:
            # If graph is empty, use spring_layout
            if not self.pos:
                self.pos = nx.spring_layout(self.graph, seed=42)
            else:
                # Place new nodes using spring layout with fixed existing nodes
                new_pos = nx.spring_layout(self.graph, pos=self.pos, fixed=list(self.pos.keys()), seed=42)
                self.pos.update(new_pos)

        node_colors = []
        for node in self.graph.nodes:
            if node in self.failed_nodes:
                node_colors.append("red")
            else:
                node_colors.append("lightblue")

        edge_colors = []
        edge_widths = []
        for edge in self.graph.edges:
            if edge in self.vulnerable_edges or (edge[1], edge[0]) in self.vulnerable_edges:
                edge_colors.append("orange")
                edge_widths.append(2)
            elif highlight_edges and edge in highlight_edges:
                edge_colors.append("green")
                edge_widths.append(3)
            else:
                edge_colors.append("black")
                edge_widths.append(1)

        if self.graph.nodes():
            nx.draw(self.graph, self.pos, ax=self.ax, with_labels=True,
                    node_color=node_colors, edge_color=edge_colors, 
                    width=edge_widths, node_size=800, font_size=10, font_weight='bold')

            labels = nx.get_edge_attributes(self.graph, 'weight')
            nx.draw_networkx_edge_labels(self.graph, self.pos, edge_labels=labels, font_size=9)

        self.canvas.draw()


# ============================================================
# ADD NODE & EDGE
# ============================================================

    def add_node(self):
        name = simpledialog.askstring("City Name", "Enter city name:")
        if name:
            self.graph.add_node(name)
            self.draw_graph()

    def add_edge(self):
        n1 = simpledialog.askstring("Road", "From city:")
        n2 = simpledialog.askstring("Road", "To city:")
        w = simpledialog.askinteger("Distance", "Enter distance:")

        if n1 and n2 and w:
            self.graph.add_edge(n1, n2, weight=w)
            self.draw_graph()


# ============================================================
# MARK VULNERABLE ROAD
# ============================================================

    def mark_vulnerable(self):
        n1 = simpledialog.askstring("Vulnerable Road", "From city:")
        n2 = simpledialog.askstring("Vulnerable Road", "To city:")
        
        if n1 and n2:
            if self.graph.has_edge(n1, n2):
                self.vulnerable_edges.add((n1, n2))
                self.draw_graph()
                messagebox.showinfo(
                    "Road Marked",
                    f"Road between {n1} and {n2} marked as vulnerable"
                )
            else:
                messagebox.showerror("Error", "Road does not exist!")


# ============================================================
# Q1: DYNAMIC MST VISUALIZATION (KRUSKAL)
# ============================================================

    def show_mst(self):
        if self.graph.number_of_edges() == 0:
            return

        mst = nx.minimum_spanning_tree(self.graph, algorithm="kruskal")
        self.draw_graph(highlight_edges=mst.edges)

        messagebox.showinfo(
            "MST Generated",
            "Minimum Spanning Tree generated using Kruskal's Algorithm\n"
            "Time Complexity: O(E log V)"
        )


# ============================================================
# Q2: RELIABLE PATH FINDER (AVOID VULNERABLE ROADS)
# ============================================================

    def find_reliable_path(self):
        src = simpledialog.askstring("Source", "Enter source city:")
        dst = simpledialog.askstring("Destination", "Enter destination city:")

        if not src or not dst:
            return

        safe_graph = self.graph.copy()
        safe_graph.remove_edges_from(self.vulnerable_edges)

        try:
            path = nx.shortest_path(safe_graph, src, dst, weight="weight")
            edges = list(zip(path, path[1:]))
            self.draw_graph(highlight_edges=edges)

            messagebox.showinfo("Reliable Path", f"Path Found:\n{path}")
        except:
            messagebox.showerror("Error", "No reliable path found!")


# ============================================================
# Q3: COMMAND HIERARCHY OPTIMIZER (TREE REBALANCING)
# ============================================================

    def optimize_tree(self):
        nodes = list(self.graph.nodes)
        if len(nodes) < 3:
            messagebox.showwarning("Warning", "Not enough nodes to form a tree")
            return

        # Simulated binary tree rebalance using sorted nodes
        nodes.sort()
        self.graph.clear()

        def build_balanced_tree(arr):
            if not arr:
                return None
            mid = len(arr)//2
            root = arr[mid]
            left = build_balanced_tree(arr[:mid])
            right = build_balanced_tree(arr[mid+1:])
            if left:
                self.graph.add_edge(root, left, weight=1)
            if right:
                self.graph.add_edge(root, right, weight=1)
            return root

        build_balanced_tree(nodes)
        self.draw_graph()

        messagebox.showinfo(
            "Tree Optimized",
            "Command hierarchy rebalanced\n"
            "Longest communication path minimized"
        )


# ============================================================
# Q4: FAILURE SIMULATION & REROUTING
# ============================================================

    def simulate_failure(self):
        node = simpledialog.askstring("Failure", "Enter city to disable:")
        if node and node in self.graph.nodes:
            self.failed_nodes.add(node)
            self.graph.remove_node(node)
            self.draw_graph()

            messagebox.showinfo(
                "Failure Simulated",
                f"Node '{node}' failed.\nDisconnected regions updated."
            )


# ============================================================
# BONUS: GRAPH COLORING (FREQUENCY ASSIGNMENT)
# ============================================================

    def graph_coloring(self):
        if self.graph.number_of_nodes() == 0:
            messagebox.showwarning("Warning", "No nodes in graph")
            return
            
        coloring = nx.coloring.greedy_color(self.graph, strategy="largest_first")
        colors = list(coloring.values())

        self.ax.clear()
        nx.draw(self.graph, self.pos, with_labels=True,
                node_color=colors, cmap=plt.cm.Set3, node_size=800)

        self.canvas.draw()

        messagebox.showinfo(
            "Graph Coloring",
            "Frequencies assigned using greedy graph coloring\n"
            "No adjacent hubs share the same channel"
        )


# ============================================================
# RESET GRAPH
# ============================================================

    def reset_graph(self):
        self.graph.clear()
        self.failed_nodes.clear()
        self.vulnerable_edges.clear()
        self.pos = {}  # Clear positions too
        self.draw_graph()


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = EmergencyNetworkGUI(root)
    root.mainloop()