# UC7 – Analyze time and space complexity of DFS with different graph sizes

from typing import Dict, List, Set
import time


class Graph:
    """Graph for DFS complexity analysis."""

    def __init__(self, vertices: int) -> None:
        self.adj_list: Dict[int, List[int]] = {i: [] for i in range(vertices)}

    def add_edge(self, u: int, v: int) -> None:
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)

    def dfs(self, start: int) -> int:
        visited: Set[int] = set()
        self._dfs_recursive(start, visited)
        return len(visited)

    def _dfs_recursive(self, node: int, visited: Set[int]) -> None:
        visited.add(node)
        for neighbor in self.adj_list[node]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited)


def generate_graph(size: int) -> Graph:
    """Generate a simple connected graph."""
    graph = Graph(size)
    for i in range(size - 1):
        graph.add_edge(i, i + 1)
    return graph


def analyze_performance(sizes: List[int]) -> None:
    """Analyze DFS performance."""
    for size in sizes:
        graph = generate_graph(size)

        start_time = time.time()
        space_used = graph.dfs(0)
        end_time = time.time()

        print(
            f"Nodes: {size}, Time: {end_time - start_time:.6f}s, Space (visited): {space_used}"
        )


def main() -> None:
    """Main execution function."""
    sizes: List[int] = [10, 100, 1000, 5000]

    print("DFS Complexity Analysis:")
    analyze_performance(sizes)


if __name__ == "__main__":
    main()