from custom_queue import LinkedQueue


class GraphMatrix:
    """Representasi Graf menggunakan Adjacency Matrix (Array 2D)."""
    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed
        # Inisialisasi matriks V x V bernilai 0
        self.matrix = [[0 for _ in range(num_vertices)]for _ in range(num_vertices)]

    def add_edge(self, u, v, weight=1):
        """Menambahkan sisi antara simpul u dan v."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Menghapus sisi antara simpul u dan v."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        self.matrix[u][v] = 0
        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        """Memeriksa koneksi langsung u ke v dalam waktu O(1)."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self.matrix[u][v] != 0

    def _validate_vertex(self, v):
        if not 0 <= v < self.num_vertices:
            raise IndexError(f"Indeks simpul {v} di luar jangkauan "f"(0..{self.num_vertices - 1})!")

    def display(self):
        """Menampilkan isi Adjacency Matrix ke terminal."""
        for row in self.matrix:
            print(" ".join(f"{val:2d}" for val in row))


if __name__ == "__main__":
    print("=== Tugas 1 membuat graf ===")
    graph = GraphMatrix(5, directed=False)
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
    for u, v in edges:
        graph.add_edge(u, v)

    print("Adjacency Matrix (Undirected):")
    graph.display()