import math
import tkinter as tk
from tkinter import filedialog, messagebox
from tsp_solver import MetricTSPSolver


class TSPVisualizerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Metric TSP visualizer -> Courier route optimizer")
        self.root.geometry("980x680")
        self.root.configure(bg="#f4f6f9")

        self.solver = MetricTSPSolver()
        self.node_positions = []
        self.mst_edges = []
        self.mst_cost = 0
        self.tour_nodes = []
        self.tour_edges = []
        self.tour_cost = 0

        control_frame = tk.Frame(self.root, pady=10)
        control_frame.grid(row=0, column=0)

        self.load_button = tk.Button(
            control_frame, text="Load matrix", width=14,
            font=("Courier", 10, "bold"), command=self.load_matrix_file
        )
        self.load_button.grid(row=0, column=0, padx=8)

        self.mst_button = tk.Button(
            control_frame, text="Compute MST", width=14, state=tk.DISABLED,
            font=("Courier", 10, "bold"), command=self.compute_mst
        )
        self.mst_button.grid(row=0, column=1, padx=8)

        self.tour_button = tk.Button(
            control_frame, text="Courier tour", width=14, state=tk.DISABLED,
            font=("Courier", 10, "bold"), command=self.compute_tour
        )
        self.tour_button.grid(row=0, column=2, padx=8)

        self.result_label = tk.Label(
            control_frame,
            text="Metric: -\nMST cost: -\nTour cost: -",
            font=("Courier", 10, "bold"),
            justify=tk.LEFT
        )
        self.result_label.grid(row=0, column=3, padx=15)

        self.canvas = tk.Canvas(self.root, bg="white", width=860, height=540)
        self.canvas.grid(row=1, column=0, padx=60, pady=10)

    def compute_node_positions(self):
        n = self.solver.num_nodes
        center_x = int(self.canvas["width"]) / 2
        center_y = int(self.canvas["height"]) / 2
        radius = min(center_x, center_y) * 0.75

        self.node_positions = []
        for i in range(n):
            angle = -math.pi / 2 + (2 * math.pi * i) / n
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            self.node_positions.append((x, y))

    def draw_graph(self):
        self.canvas.delete("all")
        n = self.solver.num_nodes
        dist = self.solver.distance_matrix

        if n == 0 or not self.node_positions:
            return

        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = self.node_positions[i]
                x2, y2 = self.node_positions[j]
                self.canvas.create_line(x1, y1, x2, y2, fill="#bdc3c7", width=1)

        for u, v, _ in self.mst_edges:
            x1, y1 = self.node_positions[u]
            x2, y2 = self.node_positions[v]
            self.canvas.create_line(x1, y1, x2, y2, fill="#27ae60", width=4)

        for u, v, _ in self.tour_edges:
            x1, y1 = self.node_positions[u]
            x2, y2 = self.node_positions[v]
            self.canvas.create_line(x1, y1, x2, y2, fill="#2980b9", width=3, dash=(6, 3))

        active_edges = {(min(u, v), max(u, v)) for u, v, _ in self.mst_edges + self.tour_edges}
        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = self.node_positions[i]
                x2, y2 = self.node_positions[j]
                if (i, j) in active_edges:
                    lx = (x1 + x2) / 2
                    ly = (y1 + y2) / 2
                    self.canvas.create_rectangle(lx - 10, ly - 8, lx + 10, ly + 8, fill="white", outline="")
                    self.canvas.create_text(
                        lx, ly, text=str(dist[i][j]),
                        fill="#2c3e50", font=("Courier", 10, "bold")
                    )
                else:
                    lx = x1 + 0.28 * (x2 - x1)
                    ly = y1 + 0.28 * (y2 - y1)
                    self.canvas.create_rectangle(lx - 7, ly - 6, lx + 7, ly + 6, fill="white", outline="")
                    self.canvas.create_text(
                        lx, ly, text=str(dist[i][j]),
                        fill="#7f8c8d", font=("Courier", 8)
                    )

        node_radius = 24
        for i, (x, y) in enumerate(self.node_positions):
            fill_color = "#f39c12" if i == 0 else "#ecf0f1"
            outline_color = "#d35400" if i == 0 else "#2c3e50"
            self.canvas.create_oval(
                x - node_radius, y - node_radius,
                x + node_radius, y + node_radius,
                fill=fill_color, outline=outline_color, width=2
            )
            label = "1\n(D)" if i == 0 else str(i + 1)
            self.canvas.create_text(
                x, y,
                text=label,
                fill="#2c3e50", font=("Courier", 9, "bold"),
                justify=tk.CENTER
            )

    def load_matrix_file(self):
        file_path = filedialog.askopenfilename(
            initialdir=".",
            title="Select distance matrix file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not file_path:
            return

        try:
            self.solver.load_distance_matrix(file_path)
        except Exception as error:
            messagebox.showerror("Invalid Matrix", str(error))
            return

        self.mst_edges = []
        self.mst_cost = 0
        self.tour_nodes = []
        self.tour_edges = []
        self.tour_cost = 0

        is_metric, violation = self.solver.is_metric_graph()
        if is_metric:
            metric_status = "Yes (triangle inequality holds)"
        else:
            a, b, c = violation
            metric_status = f"No (violated by {a}->{b}->{c})"

        self.result_label.config(
            text=f"Metric: {metric_status}\nMST cost: -\nTour cost: -"
        )

        self.compute_node_positions()
        self.draw_graph()

        self.mst_button.config(state=tk.NORMAL)
        self.tour_button.config(state=tk.DISABLED)

    def compute_mst(self):
        if self.solver.num_nodes == 0:
            return

        self.mst_edges, self.mst_cost = self.solver.compute_minimum_spanning_tree(start_node=0)
        self.tour_nodes = []
        self.tour_edges = []
        self.tour_cost = 0

        current_lines = self.result_label.cget("text").splitlines()
        metric_line = current_lines[0] if current_lines else "Metric: -"

        self.result_label.config(
            text=f"{metric_line}\nMST cost: {self.mst_cost} km\nTour cost: -"
        )

        self.draw_graph()
        self.tour_button.config(state=tk.NORMAL)

    def compute_tour(self):
        if not self.mst_edges:
            return

        self.tour_nodes, self.tour_edges, self.tour_cost = (
            self.solver.compute_approximate_tsp_tour(self.mst_edges, start_node=0)
        )

        current_lines = self.result_label.cget("text").splitlines()
        metric_line = current_lines[0] if len(current_lines) > 0 else "Metric: -"
        mst_line = current_lines[1] if len(current_lines) > 1 else "MST cost: -"

        route_str = " -> ".join(str(node + 1) for node in self.tour_nodes)
        self.result_label.config(
            text=f"{metric_line}\n{mst_line}\nTour ({self.tour_cost} km): {route_str}"
        )

        self.draw_graph()
