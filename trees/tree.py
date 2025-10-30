class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.head = None
    
    def add_left_node(self,value):
        if self.head == None:
            new_node = TreeNode(value=value)
            self.head = new_node
            return
        
        tmp = self.head
        while tmp.left != None:
            tmp = tmp.left
        
        new_node = TreeNode(value=value)
        tmp.left = new_node
    
    def add_right_node(self,value):
        if self.head == None:
            self.head = TreeNode(value)
            return
        
        tmp = self.head
        while tmp.right != None:
            tmp = tmp.right
        
        tmp.right = TreeNode(value=value)
    
    def print_tree(self,order_num):
        if order_num == 1:
            self.pre_order(self.head)
        elif order_num == 2:
            self.in_order(self.head)
        elif order_num == 3:
            self.post_order(self.head)
    def pre_order(self,head):
        if head == None:
            return
        
        print(head.value)
        self.pre_order(head.left)
        self.pre_order(head.right)
    def in_order(self,head):
        if head == None:
            return
        
        self.in_order(head.left)
        print(head.value)
        self.in_order(head.right)
    
    def post_order(self,head):
        if head == None:
            return
    
        self.post_order(head.left)
        self.post_order(head.right)
        print(head.value)

    def level_order(self):
        tmp = self.head
        queue = []
        queue.append(tmp)

        while len(queue) != 0:
            front_node = queue.pop()
            print(front_node.value)

            if front_node.left != None:
                queue.append(front_node.left)
            
            if front_node.right != None:
                queue.append(front_node.right)



def height_of_tree(head):
    if head == None:
        return 0
    
    left_height = height_of_tree(head.left)
    right_height = height_of_tree(head.right)
    return max(left_height,right_height) + 1



tree = Tree()
tree.add_left_node(4)
tree.add_right_node(3)
tree.add_left_node(2)
tree.add_left_node(32)
tree.add_right_node(33)
tree.add_right_node(344)
tree.add_left_node(56)
print(height_of_tree(tree.head))
# tree.print_tree(1)
# tree.print_tree(2)
# tree.print_tree(3)
# tree.level_order()

