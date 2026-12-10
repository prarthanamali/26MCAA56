# ================================================================
# PROJECT: SEVA KENDRA BANK
# MODULE: CUSTOMER PRIORITY SERVICE
# Selects the next waiting customer based on priority
# ================================================================

class CustomerPriorityService:
    """
    CustomerPriorityService manages a list of customers waiting
    for priority service at the bank desk.
    """
    def __init__(self):
        # List of waiting customer dictionaries
        self.waiting_list = []
        # Counter to track arrival sequence (used to break ties fairly)
        self.arrival_counter = 0
        # Stores the most recently selected/served customer
        self.last_served = None

    def is_empty(self):
        """Check if there are any customers waiting."""
        return len(self.waiting_list) == 0

    def add_customer(self, name, identifier, priority, service="General Banking"):
        """
        Adds a customer to the priority service waiting list.
        Each customer gets an arrival_order to resolve priority ties.
        """
        # Validate inputs
        if not name or not str(name).strip():
            return False, "Customer Name is required."

        if not identifier or not str(identifier).strip():
            return False, "Account Number or Identifier is required."

        try:
            priority_val = int(priority)
            if priority_val < 1:
                return False, "Priority value must be a positive number (1 or higher)."
        except (ValueError, TypeError):
            return False, "Priority must be a valid integer number."

        # Increment arrival counter for FIFO tie-breaking
        self.arrival_counter += 1

        customer = {
            "arrival_order": self.arrival_counter,
            "name": str(name).strip(),
            "identifier": str(identifier).strip(),
            "priority": priority_val,
            "service": str(service).strip() if service else "General Banking"
        }

        self.waiting_list.append(customer)
        return True, f"Customer '{customer['name']}' (Priority {priority_val}) added to priority waiting list."

    def select_next_customer(self):
        """
        Selects the next customer to be served:
        1. Finds the customer with the highest priority value.
        2. If two or more customers have the same highest priority,
           selects the one who arrived first (smaller arrival_order).
        3. Removes the selected customer from the waiting list.
        """
        if self.is_empty():
            return None, "No customers are currently waiting in the priority service list."

        # Start by assuming the first customer is the best choice
        best_index = 0

        # Compare with every other waiting customer
        for i in range(1, len(self.waiting_list)):
            current_customer = self.waiting_list[i]
            best_customer = self.waiting_list[best_index]

            # Rule 1: Highest priority wins
            if current_customer["priority"] > best_customer["priority"]:
                best_index = i
            # Rule 2: If priorities are identical, the one who arrived earlier wins
            elif current_customer["priority"] == best_customer["priority"]:
                if current_customer["arrival_order"] < best_customer["arrival_order"]:
                    best_index = i

        # Remove the chosen customer from the waiting list
        selected_customer = self.waiting_list.pop(best_index)
        self.last_served = selected_customer

        message = (
            f"Now serving customer '{selected_customer['name']}' "
            f"(Priority {selected_customer['priority']}, Account: {selected_customer['identifier']})."
        )
        return selected_customer, message

    def get_waiting_customers(self):
        """Returns the current list of waiting customers."""
        return self.waiting_list

    def get_last_served(self):
        """Returns the customer who was most recently selected/served."""
        return self.last_served

    def reset(self):
        """Resets the priority service waiting list."""
        self.waiting_list = []
        self.arrival_counter = 0
        self.last_served = None
        return True, "Customer priority waiting list has been reset."
