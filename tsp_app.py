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
        