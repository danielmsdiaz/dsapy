class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
class BinarySearchTree:
    def __init__(self):
        self.root = None
        
    def insert(self, data):
        new_node = Node(data)
        
        if(self.root is None):
            self.root = new_node
            return True
            
        temp = self.root
        while True:
            if(data == temp.data):
                return False

            if(data < temp.data):
                if(temp.left is None):
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if(temp.right is None):
                    temp.right = new_node
                    return True
                temp = temp.right
                
    def contains(self, data):
        temp = self.root

        while(temp is not None):
            if(data == temp.data):
                return True
            elif(data < temp.data):
                temp = temp.left
            else:
                temp = temp.right

        return False
            
                
        
if __name__ == "__main__":             
    my_tree = BinarySearchTree()
    my_tree.insert(12)
    my_tree.insert(22)
    print(my_tree.contains(11))
        
