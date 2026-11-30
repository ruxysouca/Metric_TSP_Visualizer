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