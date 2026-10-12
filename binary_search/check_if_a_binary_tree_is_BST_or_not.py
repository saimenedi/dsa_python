class Node:
  def __init__(self, value):
    self.data = value
    self.right = None
    self.left = None


def isBstUtil(node, min_val, max_val):
  if node is None:
    return True

  if node.data < min_val or node.data > max_val:
    return False

  return (isBstUtil(node.left, min_val, node.data-1) and isBstUtil(node.right, node.data+1, max_val))


def isBst(root):
  return isBstUtil(root, float('-inf'), float('inf'))

if __name__ == "__main__":
  root = Node(10)
  root.left = Node(5)
  root.right = Node(20)
  root.right.left = Node(9)
  root.right.right = Node(25)

  if isBst(root):
    print("true")
  else:
    print("false")