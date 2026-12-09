class Node:
  def __init__(self, x):
    self.data = x
    self.left = None
    self.right = None

def kthSmallestRecur(root, cnt, k):
  if root is None:
    return -1

  left = kthSmallestRecur(root.left, cnt, k)

  if left != -1:
    return left

  cnt[0] += 1


  if cnt[0] == k:
    return root.data

  right = kthSmallestRecur(root.right, cnt, k)
  return right

def kthSmallest(root, k):
  cnt = [0]
  return kthSmallestRecur(root, cnt, k)

if __name__ == "__main__":

  root = Node(20)
  root.left = Node(8)
  root.right = Node(22)
  root.left.left = Node(4)
  root.left.right = Node(12)
  root.left.right.left = Node(10)
  root.left.right.right = Node(14)
  k = 3  

  print(kthSmallest(root, k))