#Python Code for simple insertion and display
# Define a Node class to represent each element in the linked list
class Node:
    def __init__(self, data):
        self.data = data # Store data
        self.next = None # Initialize next pointer as None
        
head = None
          
def sample_data():
    global head
            # Create nodes and link them together
    head = Node(10) # First node
    second = Node(20) # Second node
    third = Node(30) # Third node
    fourth = Node(40) # Fourth node
            # Connect the nodes
    head.next = second
    second.next = third
    third.next = fourth

def traverse_list():
        # Traverse and print the linked list
            global head
            current = head
            while current != None:
                print(current.data, end=", ")
                current = current.next
            print()

def insert_at_begining(value):
            global head
            new_node = Node(value)
            new_node.next = head
            head = new_node
            print(" \n new node inserted !!!")

def insert_at_end(value):
            global head
            new_node = Node(value)
            if head == None:
                head = new_node 
            else :
                current = head
                while current.next != None:
                    current = current.next
                    current.next = new_node
            print(" \n inserted at end !!!")

def insert_at_position(value, insert_pos):
        global head
        if(head==None):
            print("empty list !!!!")
            return
        
        new_node = Node(value)
        current_pos = 0
        current = head
        while current_pos != (insert_pos-1) and current != None:
            current_pos = current_pos + 1 #1,2,3,4,5,
            current = current.next
            if(current == None):
                print("insert position dose'nt exist !!")
            else:
                new_node.next = current.next
                current.next = new_node
                print("new node inserted !!! ")    


def searching(value):
    pos = 0
    current = head
    while current != None:
        if value == current.data:
            print(f"found at {pos} position")
            break
        current = current.next
        pos += 1
        
    if  current == None:
        print('Not found')
        

def delete_beging():
    global head
    if head == None:
        print('List is empty')
    else:
        head = head.next
        
def delete_end():
    global head
    if head == None:
        print('list is empty')
    elif head.next == None:
        head = None
    else:
        current = head
        while current.next.next != None:
            current = current.next
        current.next = None
        
        
def delete_at_POS(value):
    global head
    pos = 0
    if head == None:
        print("List is empty")
        
    elif head.data == value:
        head = head.next
    
    else:
        current = head 
        while current != None:
            if current.next.data == value:
                # print(current)
                current.next = current.next.next
                print(f"found at {pos} position")
                break
            current = current.next
            pos += 1
            
        if  current == None:
            print('Not found')

#------------------
sample_data()
traverse_list()
# insert_at_begining(6)
# traverse_list()
# insert_at_end(14)
# traverse_list()
# insert_at_position(8, 7)
# traverse_list()
# searching(40)
# delete_beging()
# delete_end()
delete_at_POS(30)
traverse_list()





