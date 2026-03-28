# UC6 – Find path between two nodes using DFS

from typing import Dict, List, Set, Optional


class Graph:
    """Graph implementation to find path using DFS."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def find_path(self, start: int, target: int) -> Optional[List[int]]:
        """
        Find path between two nodes using DFS.

        :param start: Source node
        :param target: Destination node
        :return: Path list or None
        """
        visited: Set[int] = set()
        path: List[int] = []

        if self._dfs(start, target, visited, path):
            return path
        return None

    def _dfs(
        self, node: int, target: int, visited: Set[int], path: List[int]
    ) -> bool:
        """Recursive DFS helper with backtracking."""
        visited.add(node)
        path.append(node)

        if node == target:
            return True

        for neighbor in self.adj_list.get(node, []):
            if neighbor not in visited:
                if self._dfs(neighbor, target, visited, path):
                    return True

        path.pop()  # backtrack
        return False


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    path = graph.find_path(0, 4)

    if path:
        print("Path found:", path)
    else:
        print("No path found")


if __name__ == "__main__":
    main()