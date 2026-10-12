class Node:
  def __init__(self, data):
    self.data = data
    self.left = None
    self.right = None

def getCount(root, l, h):
  if root is None:
    return 0

  if root.data <= h and root.data >= l:
    return 1 + getCount(root.left, l, h) \
             + getCount(root.right, l, h)

  elif root.data < 1:
    return getCount(root.right, l, h)

  else:
    return getCount(root.left, l, h)

if __name__ == "__main__":
  root = Node(10)
  root.left = Node(5)
  root.right = Node(50)
  root.left.left = Node(1)
  root.right.left = Node(40)
  root.right.right = Node(100)

  l = 5
  h = 45

  print(getCount(root, l, h))