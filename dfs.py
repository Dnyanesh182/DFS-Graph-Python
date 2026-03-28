# UC2 – Implement DFS traversal using iterative approach with stack

from typing import Dict, List, Set


class Graph:
    """Graph implementation for iterative DFS."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def dfs(self, start: int) -> List[int]:
        """
        Perform DFS using stack.

        :param start: Starting node
        :return: DFS traversal order
        """
        if start not in self.adj_list:
            return []

        visited: Set[int] = set()
        stack: List[int] = [start]
        traversal: List[int] = []

        while stack:
            node = stack.pop()

            if node not in visited:
                visited.add(node)
                traversal.append(node)

                # Add neighbors in reverse for consistent order
                for neighbor in reversed(self.adj_list[node]):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return traversal


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.dfs(0)

    print("DFS Traversal (Iterative):", traversal)


if __name__ == "__main__":
    main()