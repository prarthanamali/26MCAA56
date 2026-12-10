# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: BINARY SEARCH TREE (BST) FOR CUSTOMER ACCOUNT ACCESS
# ================================================================

# BSTNode represents a single customer node in the Binary Search Tree
class BSTNode:
    def __init__(self, account_number, customer_data):
        self.account_number = int(account_number)   # Account number used as search key
        self.data = customer_data                   # Customer details dictionary
        self.left = None                            # Left subtree (smaller account numbers)
        self.right = None                           # Right subtree (larger account numbers)


# BinarySearchTree manages efficient storage and lookup of customer accounts
class BinarySearchTree:
    def __init__(self):
        self.root = None    # Points to the root node (initially empty)

    # -------------------------------------------------------------
    # 1. INSERT OPERATION
    # Inserts a new customer record into the BST based on account number.
    # -------------------------------------------------------------
    def insert(self, customer_data):
        try:
            acc_num = int(customer_data['account_number'])
        except (ValueError, KeyError):
            return False

        new_node = BSTNode(acc_num, customer_data)

        # Case 1: If tree is empty, new node becomes the root
        if self.root is None:
            self.root = new_node
            return True

        # Case 2: Traverse the tree to find the correct insertion spot
        current = self.root
        while True:
            if acc_num < current.account_number:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            elif acc_num > current.account_number:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right
            else:
                # Duplicate account number: update existing data
                current.data = customer_data
                return True

    # -------------------------------------------------------------
    # 2. SEARCH OPERATION
    # Searches for a customer record by account number in O(log n) time.
    # -------------------------------------------------------------
    def search(self, account_number):
        try:
            target = int(account_number)
        except ValueError:
            return None

        current = self.root
        while current is not None:
            if target == current.account_number:
                return current.data
            elif target < current.account_number:
                current = current.left
            else:
                current = current.right

        # Account number not found
        return None

    # -------------------------------------------------------------
    # 3. DELETE OPERATION
    # Removes a customer record by account number from the BST.
    # -------------------------------------------------------------
    def delete(self, account_number):
        try:
            target = int(account_number)
        except ValueError:
            return False

        self.root, deleted = self._delete_recursive(self.root, target)
        return deleted

    def _delete_recursive(self, current, target):
        if current is None:
            return None, False

        deleted = False
        if target < current.account_number:
            current.left, deleted = self._delete_recursive(current.left, target)
        elif target > current.account_number:
            current.right, deleted = self._delete_recursive(current.right, target)
        else:
            deleted = True
            # Case 1: Node with only one child or no child
            if current.left is None:
                return current.right, True
            elif current.right is None:
                return current.left, True

            # Case 2: Node with two children (find inorder successor - smallest in right subtree)
            successor = self._min_value_node(current.right)
            current.account_number = successor.account_number
            current.data = successor.data
            current.right, _ = self._delete_recursive(current.right, successor.account_number)

        return current, deleted

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # -------------------------------------------------------------
    # 4. INORDER TRAVERSAL
    # Returns all customer records in sorted order by account number.
    # -------------------------------------------------------------
    def inorder(self, node=None, is_root=True):
        if is_root:
            node = self.root
        if node is None:
            return []

        result = []
        result.extend(self.inorder(node.left, False))
        result.append(node.data)
        result.extend(self.inorder(node.right, False))
        return result
