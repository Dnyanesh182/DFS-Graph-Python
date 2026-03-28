# UC1 – Implement DFS traversal on a graph using recursion (adjacency list)

from typing import Dict, List, Set


class Graph:
    """Graph implementation using adjacency list."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge to graph (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def dfs(self, start: int) -> List[int]:
        """
        Perform DFS traversal using recursion.

        :param start: Starting node
        :return: DFS traversal order
        """
        if start not in self.adj_list:
            return []

        visited: Set[int] = set()
        traversal: List[int] = []

        self._dfs_recursive(start, visited, traversal)
        return traversal

    def _dfs_recursive(self, node: int, visited: Set[int], traversal: List[int]) -> None:
        """Recursive DFS helper."""
        visited.add(node)
        traversal.append(node)

        for neighbor in self.adj_list[node]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, traversal)


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.dfs(0)

    print("DFS Traversal:", traversal)


if __name__ == "__main__":
    main()