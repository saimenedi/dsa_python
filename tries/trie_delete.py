class TrieNode:
  def __init__(self):
    self.children = [None] * 26
    self.isEndOfWord = False


def isItFreeNode(node):
  for i in range(26):
    if node.children[i] is not None:
      return False
  return True


def deleteHelper(node, key, depth):
  if node is None:
    return None

  if depth == len(key):

    if not node.isEndOfWord:
      return node

    node.isEndOfWord = False

    if depth != 0 and isItFreeNode(node):
      return None

    return node

  index = ord(key[depth]) - ord('a')

  node.children[index] = deleteHelper(
    node.children[index], key, depth + 1
  )

  if depth != 0 and not node.isEndOfWord and isItFreeNode(node):
    return None

  return node

def deleteKey(root, key):
  if root is None or not key:
    return

  deleteHelper(root, key, 0)

def insert(root, key):
  curr = root
  for ch in key:
    index = ord(ch) - ord('a')

    if curr.children[index] is None:
      curr.children[index] = TrieNode()

    curr = curr.children[index]
  curr.isEndOfWord = True

def search(root, key):
  curr = root
  for ch in key:
    index = ord(ch) - ord('a')

    if curr.children[index] is None:
      return False

    if curr.children[index] is None:
      return False

    curr = curr.children[index]

  return curr.isEndOfWord


if __name__ == "__main__":

   root = TrieNode()

   words = ["car", "card", "care", "dog"]

   for word in words:
     insert(root, word)

   key = "card"

   deleteKey(root, key)

   for w in words:
     if search(root, w):
       print(w, end=" ")