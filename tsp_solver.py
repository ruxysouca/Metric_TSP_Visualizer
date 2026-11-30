class MetricTSPSolver:

    def __init__(self, distance_matrix = None):
        self.distance_matrix = distance_matrix if distance_matrix is not None else []
        self.num_nodes = len(self.distance_matrix)

    def load_distance_matrix(self, file_path):
        matrix = []
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                stripped = line.strip()
                if stripped:
                    row = [float(value) if "." in value else int(value) for value in stripped.split()]
                    matrix.append(row)

        if not matrix:
            raise ValueError("The input file is empty.")

        size = len(matrix)
        for row in matrix:
            if len(row) != size:
                raise ValueError("Distance matrix must be square (n x n).")

        self.distance_matrix = matrix
        self.num_nodes = size
        return self.distance_matrix

    def is_metric_graph(self):
        n = self.num_nodes
        dist = self.distance_matrix

        for a in range(n):
            for b in range(n):
                if a == b:
                    continue
                for c in range(n):
                    if c == a or c == b:
                        continue
                    if dist[a][b] + dist[b][c] < dist[a][c]:
                        return False, (a + 1, b + 1, c + 1)

        return True, None

    def compute_minimum_spanning_tree(self, start_node = 0):
        n = self.num_nodes
        if n == 0:
            return [], 0

        dist = self.distance_matrix
        min_edge_cost = [float("inf")] * n
        parent = [-1] * n
        visited = [False] * n

        min_edge_cost[start_node] = 0
        mst_edges = []
        total_mst_cost = 0

        for _ in range(n):
            u = -1
            best_cost = float("inf")
            for node in range(n):
                if not visited[node] and min_edge_cost[node] < best_cost:
                    best_cost = min_edge_cost[node]
                    u = node

            if u == -1:
                break

            visited[u] = True
            total_mst_cost += min_edge_cost[u]

            if parent[u] != -1:
                mst_edges.append((parent[u], u, dist[parent[u]][u]))

            for v in range(n):
                if not visited[v] and 0 < dist[u][v] < min_edge_cost[v]:
                    min_edge_cost[v] = dist[u][v]
                    parent[v] = u

        return mst_edges, total_mst_cost
