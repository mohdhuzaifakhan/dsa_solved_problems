from linked_list import LinkedList


l_list = LinkedList()
l_list.add_node_at_front(1)
l_list.add_node_at_front(2)
l_list.add_node_at_front(3)
l_list.add_node_at_front(4)

head = l_list.head

def reverse_in_k_group(head,k):
    
