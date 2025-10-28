from linked_list import LinkedList


l_list = LinkedList()
l_list.add_node_at_front(1)
l_list.add_node_at_front(2)
l_list.add_node_at_front(3)
l_list.add_node_at_front(4)

head = l_list.head

def print_list(head):
    if head == None:
        return

    print(head.data)
    print_list(head=head.next)

print_list(head=head)
def reverse_linked_list(head):
    prev = None
    next_node = None

    curr = head

    while curr != None:
        next_node = curr.next 
        curr.next = prev
        prev = curr
        curr = next_node
    
    return prev

reverse_list = reverse_linked_list(head=head)
print_list(reverse_list)

