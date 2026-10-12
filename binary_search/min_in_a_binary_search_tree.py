class Node:
  def __init__(self, x):
    self.data = x
    self.left = None
    self.right = None

def minValue(root):
  if root.left is None:
    return root.data

  return minValue(root.left)

if __name__ == "__main__":
  root = Node(5)
  root.left = Node(4)
  root.right = Node(6)
  root.left.left = Node(3)
  root.right.right = Node(7)
  root.left.left.left = Node(1)

  print(minValue(root))