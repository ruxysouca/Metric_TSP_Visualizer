import math
import os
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
        radius = min(center_x, center_y)  * 0.75

        self.node_positions = []
        for i in range(n):
            angle = -math.pi / 2 + (2 * math.pi * i) / n
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            self.node_positions.append((x, y))

    def load_matrix_file(self):
        pass

    def compute_mst(self):
        pass

    def compute_tour(self):
        pass

