class Node:
    def __init__(self, value: int):
        self.data = value
        self.next = None
    


class LinkedList:
    def __init__(self):
        self.head = None
    

    def add_node_at_front(self, value):

        if self.head == None:
            self.head = Node(value=value)
        else :
        
            tmp = self.head

            while tmp.next != None:
                tmp = tmp.next
            
            tmp.next = Node(value=value)
    
    def print_list(self):
        tmp: Node = self.head

        while tmp != None:
            print(tmp.data)
            tmp = tmp.next
        


# linked_list = LinkedList()
# linked_list.add_node_at_front(4)
# linked_list.add_node_at_front(1)
# linked_list.add_node_at_front(2)
# linked_list.add_node_at_front(3)
# linked_list.print_list()

