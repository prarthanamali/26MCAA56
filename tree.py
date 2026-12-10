
# TreeNode represents a single unit in the bank organizational structure
class TreeNode:
    def __init__(self, name, unit_type="Branch"):
        self.name = name              # Unit name (e.g., Head Office, Main Branch, Loan Dept)
        self.unit_type = unit_type    # Type (e.g., Head Office, Branch, Department)
        self.left = None              # Left sub-unit
        self.right = None             # Right sub-unit


# BinaryTree manages the hierarchical structure of the bank
class BinaryTree:
    def __init__(self):
        self.root = None              # Top-level bank unit (initially empty)

    # -------------------------------------------------------------
    # 1. INSERT OPERATION
    # Adds a new branch or department to the bank structure.
    # -------------------------------------------------------------
    def insert(self, name, unit_type="Branch", parent_name=None, position="left"):
        new_node = TreeNode(name, unit_type)
        
        # If tree is empty, new node becomes the root
        if self.root is None:
            self.root = new_node
            return True, f"'{name}' established as Main Bank Office."

        # If no parent specified, insert at the first available spot
        if not parent_name:
            queue = [self.root]
            while queue:
                current = queue.pop(0)
                if current.left is None:
                    current.left = new_node
                    return True, f"'{name}' added under '{current.name}'."
                else:
                    queue.append(current.left)

                if current.right is None:
                    current.right = new_node
                    return True, f"'{name}' added under '{current.name}'."
                else:
                    queue.append(current.right)
            return True, f"'{name}' added to Bank Structure."

        # Find the parent node
        parent_node = self.find(self.root, parent_name)
        if parent_node is None:
            return False, f"Parent unit '{parent_name}' not found."

        # Insert at the specified position (left or right)
        if position == "left":
            if parent_node.left is None:
                parent_node.left = new_node
                return True, f"'{name}' added under '{parent_name}'."
            else:
                return False, f"'{parent_name}' already has a left sub-unit ({parent_node.left.name})."
        else:
            if parent_node.right is None:
                parent_node.right = new_node
                return True, f"'{name}' added under '{parent_name}'."
            else:
                return False, f"'{parent_name}' already has a right sub-unit ({parent_node.right.name})."

    # -------------------------------------------------------------
    # 2. SEARCH / FIND HELPER
    # Recursively searches for a node by name.
    # -------------------------------------------------------------
    def find(self, current, name):
        if current is None:
            return None
        if current.name.strip().lower() == name.strip().lower():
            return current
        
        left_result = self.find(current.left, name)
        if left_result is not None:
            return left_result
        
        return self.find(current.right, name)

   
    def inorder(self, node=None, is_root=True):
        if is_root:
            node = self.root
        if node is None:
            return []
        
        result = []
        result.extend(self.inorder(node.left, False))
        result.append({"name": node.name, "type": node.unit_type})
        result.extend(self.inorder(node.right, False))
        return result

   
    def preorder(self, node=None, is_root=True):
        if is_root:
            node = self.root
        if node is None:
            return []
        
        result = []
        result.append({"name": node.name, "type": node.unit_type})
        result.extend(self.preorder(node.left, False))
        result.extend(self.preorder(node.right, False))
        return result

   
    def postorder(self, node=None, is_root=True):
        if is_root:
            node = self.root
        if node is None:
            return []
        
        result = []
        result.extend(self.postorder(node.left, False))
        result.extend(self.postorder(node.right, False))
        result.append({"name": node.name, "type": node.unit_type})
        return result

    # -------------------------------------------------------------
    # HELPER: Get all unit names for selection dropdowns
    # -------------------------------------------------------------
    def get_all_units(self):
        units = []
        for item in self.preorder():
            units.append(item["name"])
        return units

    # -------------------------------------------------------------
    # HELPER: Display bank structure list with parent info
    # -------------------------------------------------------------
    def display_structure(self):
        units = []
        if self.root is None:
            return units
        
        queue = [(self.root, "Main Bank")]
        while queue:
            node, parent_name = queue.pop(0)
            units.append({
                "name": node.name,
                "type": node.unit_type,
                "reporting_to": parent_name if node != self.root else "Headquarters",
                "left_child": node.left.name if node.left else "None",
                "right_child": node.right.name if node.right else "None"
            })
            if node.left:
                queue.append((node.left, node.name))
            if node.right:
                queue.append((node.right, node.name))
        return units
