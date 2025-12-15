class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        

head = None    
tail = None
   
def inserting_node():
    global head,tail
    head = Node(10)
    second = Node(20)
    third = Node(30)
    fourth = Node(40)
    fifth = Node(50)
    tail = Node(60)
    
    # connecting next nodes
    head.next = second
    second.next = third
    third.next = fourth
    fourth.next = fifth
    fifth.next = tail
    tail.next = None
    
    # connecting previous node
    tail.prev = fifth
    fifth.prev = fourth
    fourth.prev = third
    third.prev = second
    second.prev = head
    head.prev = None
    
def traverse_list():
        # Traverse and print the linked list
    global head
    current = head
    while current != None:
        print(current.data, end=", ")
        current = current.next
    print()
    

def insert_at_beging(value):
    global head
    new_node = Node(value)
    new_node.prev = None
    new_node.next = head
    head.prev = new_node
    head = new_node
    # print(f"\n new node with value {value} is inserted")
    
    
# inserting at end method 1   
def insert_at_end(value):
    global head, tail
    new_node = Node(value)
    new_node.prev = tail
    tail.next = new_node
    tail = new_node
    new_node.next = None
    
    # print(f"\n new node with value {value} is inserted")
    
# inserting at end method 2   
# def insert_at_end(value):
#     global head, tail
#     new_node = Node(value)
    
#     if head == None:
#         head = new_node
#         tail = new_node
#         return
#     else:
#         current = head
#         while current.next != None:
#             current = current.next
            
#         current.next = new_node  
#         new_node.prev = current
#         tail = new_node
            
#     print(f'\n new Node inserted at tail with value {value}')

    
def insert_at_pos(value, pos):
    global head
    if(head==None):
        print("empty list !!!!")
        return
    
    new_node = Node(value)
    current_pos = 0
    current = head
    while current_pos != (pos -1) and current != None:
        current_pos = current_pos + 1 #1,2,3,4,5,
        current = current.next
    if(current == None):
        print("insert position dose'nt exist !!")
    else:
        current.next.prev = new_node
        new_node.next = current.next
        current.next = new_node
        new_node.prev = current
            
        # print("new node inserted !!! ") 



def searching(value):
    global head
    pos = 0
    current = head
    while current != None:
        if value == current.data:
            print(f'{value} found at {pos} position !!!')
            break
        current = current.next
        pos += 1
    
    if  current == None:
        print('Not found')




# -----------------------------

# creating linked list with default value
inserting_node()
# traverse_list()

# inserting at beging
# insert_at_beging(70)
# insert_at_beging(80)
# insert_at_beging(90)
# traverse_list()

# inserting at end
insert_at_end(70)
# insert_at_end(80)
# insert_at_end(90)
# traverse_list()

# inserting at position
insert_at_pos(45, 4)
# traverse_list()

# searching in linked list
searching(40)
traverse_list()




