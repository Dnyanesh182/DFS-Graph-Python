# UC5 – Apply DFS on tree structure (preorder traversal)

from typing import Optional, List


class TreeNode:
    """Binary Tree Node."""

    def __init__(self, value: int) -> None:
        self.value = value
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


class BinaryTree:
    """Binary Tree with DFS preorder traversal."""

    @staticmethod
    def preorder(root: Optional[TreeNode]) -> List[int]:
        """
        Perform DFS preorder traversal.

        :param root: Root node
        :return: Preorder traversal list
        """
        traversal: List[int] = []
        BinaryTree._dfs(root, traversal)
        return traversal

    @staticmethod
    def _dfs(node: Optional[TreeNode], traversal: List[int]) -> None:
        """Recursive DFS helper."""
        if not node:
            return

        traversal.append(node.value)  # Root
        BinaryTree._dfs(node.left, traversal)  # Left
        BinaryTree._dfs(node.right, traversal)  # Right


def main() -> None:
    """Main execution function."""
    # Create tree
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    print("Preorder Traversal:", BinaryTree.preorder(root))


if __name__ == "__main__":
    main()