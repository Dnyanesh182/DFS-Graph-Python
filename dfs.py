# UC3 – Handle disconnected graph using DFS

from typing import Dict, List, Set


class Graph:
    """Graph implementation supporting DFS on disconnected components."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def dfs_all(self) -> List[int]:
        """
        Perform DFS traversal for all components.

        :return: Full traversal list
        """
        visited: Set[int] = set()
        traversal: List[int] = []

        for node in self.adj_list:
            if node not in visited:
                self._dfs(node, visited, traversal)

        return traversal

    def _dfs(self, node: int, visited: Set[int], traversal: List[int]) -> None:
        """Recursive DFS helper."""
        visited.add(node)
        traversal.append(node)

        for neighbor in self.adj_list[node]:
            if neighbor not in visited:
                self._dfs(neighbor, visited, traversal)


def main() -> None:
    """Main execution function."""
    graph = Graph()

    # Component 1
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)

    # Component 2
    graph.add_edge(3, 4)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.dfs_all()

    print("DFS Traversal (All Components):", traversal)


if __name__ == "__main__":
    main()