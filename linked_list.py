88888888888888888888888888888888888888888888888888888888888888888888888888888888888877777777777777777777777777777774# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: LINKED LIST IMPLEMENTATION (BANK CUSTOMER RECORDS)
# ================================================================

# Node class represents a single element in the Linked List.
# It holds the customer data and a pointer to the next Node.
class Node:
    def __init__(self, data):
        self.data = data    # Dictionary containing customer information
        self.next = None    # Pointer to the next node (initially None)


# LinkedList class manages the chain of Nodes for customer records.
class LinkedList:
    def __init__(self):
        self.head = None    # Points to the first Node (initially empty)

    # -------------------------------------------------------------
    # 1. INSERT OPERATION
    # Adds a new customer record at the end of the Linked List.
    # -------------------------------------------------------------
    def insert(self, customer_data):
        new_node = Node(customer_data)
        
        # Case 1: If list is empty, new node becomes the head
        if self.head is None:
            self.head = new_node
            return True
        
        # Case 2: Traverse to the last node and link the new node
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        return True

    # -------------------------------------------------------------
    # 2. DELETE OPERATION
    # Deletes a customer by their Account Number.
    # -------------------------------------------------------------
    def delete(self, account_number):
        # Case 1: List is empty
        if self.head is None:
            return False, "Customer list is empty. No customer to delete."

        # Case 2: The customer to delete is at the head (first node)
        if str(self.head.data['account_number']) == str(account_number):
            deleted_name = self.head.data['name']
            self.head = self.head.next
            return True, f"Customer '{deleted_name}' with Account Number {account_number} was successfully deleted."

        # Case 3: Search for the node in the rest of the list
        current = self.head
        prev = None
        while current is not None and str(current.data['account_number']) != str(account_number):
            prev = current
            current = current.next

        # If customer was not found
        if current is None:
            return False, f"Customer with Account Number {account_number} was not found."

        # Unlink the node from the list
        prev.next = current.next
        deleted_name = current.data['name']
        return True, f"Customer '{deleted_name}' with Account Number {account_number} was successfully deleted."

    # -------------------------------------------------------------
    # 3. TRAVERSE / DISPLAY OPERATION
    # Traverses through all nodes and returns a list of all customer records.
    # -------------------------------------------------------------
    def display(self):
        customer_list = []
        current = self.head
        while current is not None:
            customer_list.append(current.data)
            current = current.next
        return customer_list

    # -------------------------------------------------------------
    # HELPER: Find if an account number already exists
    # -------------------------------------------------------------
    def find(self, account_number):
        current = self.head
        while current is not None:
            if str(current.data['account_number']) == str(account_number):
                return current.data
            current = current.next
        return None
