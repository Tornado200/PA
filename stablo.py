import random
class Node:

    def __init__(self, p = None, l = None, r= None, d= None):
        self.parent = p
        self.left = l
        self.right = r
        self.data = d

class Data:

    def __init__(self, val1, val2 = None):
        self.key = val1
        self.value = val2

class Tree:
    def __init__(self, r = None):
        self.root= r

def addNode (node, node_to_add):
    if (node.data.key > node_to_add.data.key):
        node.left = node_to_add 
    else:
        node.right = node_to_add
    node_to_add.parent = node

def insert (root, node):

    if root is None:
        return node

    y = None
    cur = root
    while cur!= None:
        y = cur
        if node.data.key < cur.data.key:
            cur = cur.left
        else:
            cur = cur.right
    node.parent = y

    addNode(y, node)
    return root

def inOrderTreeWalk(x):
    if x is not None:
        inOrderTreeWalk(x.left)
        print(x.data.key)
        inOrderTreeWalk(x.right)

def iterativeTreeSearch(x, k):
    while x!= None and k != x.data.key:
        if k< x.data.key:
            x = x.left
        else:
            x = x.right
    return x

def treeMinimum(x):
    while x.left != None:
        x = x.left
    return x

l = random.sample(range(1,100), 10)
print(l)


t = Tree()
for v in l:
    t.root =insert(t.root, Node(d = Data(v)))
    found = iterativeTreeSearch(t.root, v)
    print(found.data.key)
#inOrderTreeWalk(t.root)
print(treeMinimum(t.root).data.key)