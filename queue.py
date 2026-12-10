


class QueueNode:
    def __init__(self, data):
        self.data = data    # Dictionary containing token_number and customer_name
        self.next = None    # Pointer to the next person waiting behind


# Queue class manages the waiting line using a Linked List
class Queue:
    def __init__(self):
        self.front = None   # Points to the first customer in line (to be served next)
        self.rear = None    # Points to the last customer who entered the queue

    # Check if queue is empty
    def is_empty(self):
        return self.front is None

    # -------------------------------------------------------------
    # 1. ENQUEUE OPERATION
    # Adds a new customer to the rear (end) of the queue.
    # -------------------------------------------------------------
    def enqueue(self, customer_data):
        new_node = QueueNode(customer_data)
        
        # If queue is empty, both front and rear point to the new node
        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            # Attach new node to the rear and update rear pointer
            self.rear.next = new_node
            self.rear = new_node

    # -------------------------------------------------------------
    # 2. DEQUEUE OPERATION (SERVE CUSTOMER)
    # Removes and returns the customer at the front (FIFO principle).
    # -------------------------------------------------------------
    def dequeue(self):
        # Case 1: Queue is empty
        if self.is_empty():
            return None

        # Remove the node at the front
        served_customer = self.front.data
        self.front = self.front.next

        # If queue is now empty, reset rear to None
        if self.front is None:
            self.rear = None

        return served_customer

    # -------------------------------------------------------------
    # 3. DISPLAY OPERATION
    # Traverses the queue from front to rear and returns all waiting customers.
    # -------------------------------------------------------------
    def display(self):
        waiting_list = []
        current = self.front
        while current is not None:
            waiting_list.append(current.data)
            current = current.next
        return waiting_list
