class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
      
head = None  
# insert_pos = int(input("enter the position: "))
def sample_data():
    # creat nodes and link them togather
    head =  Node(23)
    second = Node(6)
    third = Node(8)
    fourth = Node(12)
    # connect the nodes 
    head.next = second
    second.next = third
    third.next = fourth 
    
def insert_at_begining(value):
    new_node =  Node(value)        # to be inserted in nth position
    new_node.next = head
    head =  new_node
    print("new node inserted !!")
    
    

# current_pos = -1
# current = head
# while current != None:
#     if current_pos == insert_pos:
#         new_node.next = current.next
#         current_pos = new_node
#     else:
#         current_pos = current_pos + 1
        
        
def traverse_list():
    # travers and print list
    global head
    current = head
    while current != None:
        print(current.data, end = ',')
        current = current.next

    

