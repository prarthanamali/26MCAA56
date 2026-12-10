# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: STACK IMPLEMENTATION & EXPRESSION CHECKER
# LIFO - Last In First Out
# ================================================================

# StackNode represents a single item in the Stack
class StackNode:
    def __init__(self, data):
        self.data = data    # Stores transaction data or character symbol
        self.next = None    # Points to the element below it in the stack


# Stack class manages the stack using a Linked List
class Stack:
    def __init__(self):
        self.top = None     # Points to the top item in the stack

    # Check if stack is empty
    def is_empty(self):
        return self.top is None

    # -------------------------------------------------------------
    # 1. PUSH OPERATION
    # Adds a new element to the top of the stack.
    # -------------------------------------------------------------
    def push(self, data):
        new_node = StackNode(data)
        new_node.next = self.top
        self.top = new_node

    # -------------------------------------------------------------
    # 2. POP OPERATION
    # Removes and returns the top element from the stack (LIFO principle).
    # -------------------------------------------------------------
    def pop(self):
        if self.is_empty():
            return None
        popped_data = self.top.data
        self.top = self.top.next
        return popped_data

    # Peek top element without removing
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # -------------------------------------------------------------
    # 3. DISPLAY OPERATION
    # Returns all elements from top to bottom.
    # -------------------------------------------------------------
    def display(self):
        items = []
        current = self.top
        while current is not None:
            items.append(current.data)
            current = current.next
        return items


# ================================================================
# EXPRESSION CHECKER USING STACK
# Checks if brackets (), {}, [] in an expression are balanced.
# ================================================================
def check_balanced_expression(expression):
    stack = Stack()
    
    # Pairs of closing and opening brackets
    bracket_pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in expression:
        # If opening bracket -> Push onto stack
        if char in "({[":
            stack.push(char)

        # If closing bracket -> Pop from stack and check matching pair
        elif char in ")}]":
            if stack.is_empty():
                return False, "Not Balanced"
            
            top_char = stack.pop()
            expected_opening = bracket_pairs[char]
            
            if top_char != expected_opening:
                return False, "Not Balanced"

    # If stack is empty at the end, expression is balanced
    if stack.is_empty():
        return True, "Balanced"
    else:
        return False, "Not Balanced"
