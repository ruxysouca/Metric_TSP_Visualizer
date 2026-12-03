# Metric TSP Visualizer

A desktop python application built with `Tkinter` that computes and visualizes a **2-Approximation solution for the Metric Traveling Salesperson Problem (TSP)** applied to a courier delivery route.

## Overview

Given a distance matrix between a depot (Node `1`) and delivery addresses, the application:
1. Validates whether the complete graph satisfies the **triangle inequality** (`d(A, B) + d(B, C) ≥ d(A, C)`).
2. Computes the **Minimum Spanning Tree (MST)** starting from the depot using **Prim's algorithm** in `O(n²)` time (highlighted in **green**).
3. Performs an **iterative preorder DFS traversal** (no recursion) of the MST and closes the Hamiltonian cycle back at the depot (highlighted in **blue**).

## Project Structure

- `tsp_solver.py` — Core graph logic (`MetricTSPSolver`): distance matrix loading, triangle inequality check, `O(n²)` Prim's MST, and iterative preorder tour construction.
- `tsp_app.py` — `Tkinter` GUI (`TSPVisualizerApp`) rendering the circular graph layout, edge weights, MST edges, and courier tour.
- `main.py` — Application entry point.
- `mat.txt` — Sample `6 × 6` symmetric distance matrix (in km).
