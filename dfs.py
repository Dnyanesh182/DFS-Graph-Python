# UC4 – Count number of nodes visited during DFS traversal

from typing import Dict, List, Set, Tuple


class Graph:
    """Graph implementation with DFS node counting."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def dfs(self, start: int) -> Tuple[List[int], int]:
        """
        Perform DFS traversal and count visited nodes.

        :param start: Starting node
        :return: (traversal list, node count)
        """
        if start not in self.adj_list:
            return [], 0

        visited: Set[int] = set()
        traversal: List[int] = []

        self._dfs(start, visited, traversal)

        return traversal, len(visited)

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

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    traversal, count = graph.dfs(0)

    print("DFS Traversal:", traversal)
    print("Total Nodes Visited:", count)


if __name__ == "__main__":
    main()