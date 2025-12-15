class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
root = None
def insert(root, key):
    # Step 1: If tree is empty, return new node
    if root is None:
        return Node(key)

    # Step 2: Compare and go left or right
    if key < root.data:
        root.left = insert(root.left, key)
    elif key > root.data:
        root.right = insert(root.right, key)

    # Step 3: return unchanged root
    return root


# inorder reading
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)
    

# preorder reading
def preorder(root):
    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# postorder reading   
def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")

# search in tree
def search(root, key):
    if root is None or root.data == key:
        return root
    
    if key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)


# delete node in tree
def findMin(root):
    current = root
    while current.left is not None:
        current = current.left
    return current

def delete(root, key):
    if root is None:
        return root
    
    # search for node 
    if key < root.data:
        return delete(root.left, key)
    elif key > root.data:
        return delete(root.right, key)
    
    # node found 
    else:
        # case 1: No child 
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        
        # case 2: if 2 child
        tamp = findMin(root.right)
        root.data = tamp.data
        root.right = delete(root.right, tamp.data)
    
    return root



# ---------------------------- # 
# inserting node in a tree
root = insert(root, 14)
# print(root)
root = insert(root, 11)
root = insert(root, 3)
root = insert(root, 13)
root = insert(root, 12)
root = insert(root, 19)
root = insert(root, 16)
root = insert(root, 45)
root = insert(root, 42)
root = insert(root, 59)

# inorder / preorder / postorder display data
# preorder(root)
# print('\n')
# inorder(root)
# print('\n')
# postorder(root)

# search in tree 
# root = search(root, 16)
# if root is None:
#     print('\n Data not found !!!')
# else:
#     print('\n Data found !!!')

# delete(root, 45)
# preorder(root)
print(root)
