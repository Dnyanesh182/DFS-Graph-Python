# UC10 – Refactor DFS implementation using clean code practices and reusable functions

from typing import Dict, List, Set


class Graph:
    """Refactored Graph with reusable DFS methods."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def dfs(self, start: int) -> List[int]:
        """
        Perform DFS from a starting node.

        :param start: Starting node
        :return: Traversal list
        """
        if start not in self.adj_list:
            return []

        visited: Set[int] = set()
        result: List[int] = []
        self._dfs_traverse(start, visited, result)
        return result

    def dfs_all(self) -> List[int]:
        """
        Perform DFS for entire graph (handles disconnected graphs).

        :return: Full traversal list
        """
        visited: Set[int] = set()
        traversal: List[int] = []

        for node in self.adj_list:
            if node not in visited:
                self._dfs_traverse(node, visited, traversal)

        return traversal

    def _dfs_traverse(self, node: int, visited: Set[int], result: List[int]) -> None:
        """Reusable DFS traversal logic."""
        visited.add(node)
        result.append(node)

        for neighbor in self.adj_list[node]:
            if neighbor not in visited:
                self._dfs_traverse(neighbor, visited, result)


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(3, 4)  # disconnected component

    print("Adjacency List:", graph.adj_list)

    print("DFS from node 0:", graph.dfs(0))
    print("Full DFS traversal:", graph.dfs_all())


if __name__ == "__main__":
    main()