# UC9 – Detect cycle in graph using DFS

from typing import Dict, List, Set


class Graph:
    """Graph implementation for cycle detection using DFS."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def has_cycle(self) -> bool:
        """Detect cycle in graph using DFS."""
        visited: Set[int] = set()

        for node in self.adj_list:
            if node not in visited:
                if self._dfs_cycle(node, visited, -1):
                    return True
        return False

    def _dfs_cycle(self, node: int, visited: Set[int], parent: int) -> bool:
        """Recursive DFS helper for cycle detection."""
        visited.add(node)

        for neighbor in self.adj_list[node]:
            if neighbor not in visited:
                if self._dfs_cycle(neighbor, visited, node):
                    return True
            elif neighbor != parent:
                return True  # cycle detected

        return False


def main() -> None:
    """Main execution function."""
    graph = Graph()

    # Create graph with cycle
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)
    graph.add_edge(2, 0)  # cycle

    print("Adjacency List:", graph.adj_list)

    if graph.has_cycle():
        print("Cycle detected in graph")
    else:
        print("No cycle detected")


if __name__ == "__main__":
    main()