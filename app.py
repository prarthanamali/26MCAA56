# ================================================================
# PROJECT: SEVA KENDRA BANK
# MAIN FLASK WEB APPLICATION
# Phase 1: Linked List, Queue, Stack, Expression Checker
# Phase 2: Binary Tree, Binary Search Tree, Graph, BFS Route Finder
# Phase 3: Searching and Sorting Operations
# Phase 4: Basic Algorithmic Problem Solving (Customer Priority Service)
# ================================================================

from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

# Phase 1 Modules
from linked_list import LinkedList
from queue import Queue
from stack import Stack, check_balanced_expression

# Phase 2 Modules
from tree import BinaryTree
from bst import BinarySearchTree
from graph import Graph

# Phase 3 Modules
from searching import linear_search, binary_search
from sorting import merge_sort, quick_sort

# Phase 4 Modules
from priority_service import CustomerPriorityService

# Initialize the Flask Web App
app = Flask(__name__)
app.secret_key = "seva_kendra_bank_secret_key"

# -------------------------------------------------------------
# GLOBAL IN-MEMORY DATA STRUCTURE INSTANCES
# -------------------------------------------------------------
# Phase 1
customer_list = LinkedList()
bank_queue = Queue()
token_counter = 101
transaction_stack = Stack()

# Phase 2
bank_tree = BinaryTree()
account_bst = BinarySearchTree()
branch_graph = Graph()

# Phase 4
priority_service = CustomerPriorityService()


# -------------------------------------------------------------
# HELPER: Pre-populate sample bank data
# -------------------------------------------------------------
def load_sample_data():
    global token_counter

    # 1. Sample Customers (Linked List & Binary Search Tree)
    sample_customers = [
        {
            "account_number": "101",
            "name": "Rahul Sharma",
            "phone": "9876543210",
            "account_type": "Savings",
            "balance": 5000.0
        },
        {
            "account_number": "102",
            "name": "Priya Patel",
            "phone": "9123456780",
            "account_type": "Current",
            "balance": 8500.0
        },
        {
            "account_number": "103",
            "name": "Amit Kumar",
            "phone": "9988776655",
            "account_type": "Savings",
            "balance": 12000.0
        },
        {
            "account_number": "105",
            "name": "Sneha Reddy",
            "phone": "9845012345",
            "account_type": "Salary",
            "balance": 24500.0
        },
        {
            "account_number": "110",
            "name": "Vikram Singh",
            "phone": "9765432109",
            "account_type": "Savings",
            "balance": 16750.0
        }
    ]

    for cust in sample_customers:
        customer_list.insert(cust)
        account_bst.insert(cust)

    # 2. Sample Queue Tokens
    bank_queue.enqueue({"token_number": "T-101", "name": "Rahul Sharma", "service": "Cash Deposit"})
    bank_queue.enqueue({"token_number": "T-102", "name": "Priya Patel", "service": "Account Inquiry"})
    bank_queue.enqueue({"token_number": "T-103", "name": "Amit Kumar", "service": "Fund Transfer"})
    token_counter = 104

    # 3. Sample Transactions (Stack)
    transaction_stack.push({
        "account_number": "101",
        "type": "Deposit",
        "amount": 500.0,
        "time": "10:15 AM"
    })
    transaction_stack.push({
        "account_number": "101",
        "type": "Withdrawal",
        "amount": 200.0,
        "time": "10:30 AM"
    })
    transaction_stack.push({
        "account_number": "102",
        "type": "Deposit",
        "amount": 1000.0,
        "time": "11:00 AM"
    })

    # 4. Sample Bank Hierarchy Structure (Binary Tree)
    bank_tree.insert("Central Headquarters", "Head Office")
    bank_tree.insert("North Zone Branch", "Main Branch", "Central Headquarters", "left")
    bank_tree.insert("South Zone Branch", "Main Branch", "Central Headquarters", "right")
    bank_tree.insert("Retail Banking Dept", "Department", "North Zone Branch", "left")
    bank_tree.insert("Commercial Banking Dept", "Department", "North Zone Branch", "right")
    bank_tree.insert("Loan & Credit Dept", "Department", "South Zone Branch", "left")
    bank_tree.insert("Treasury & Forex Dept", "Department", "South Zone Branch", "right")

    # 5. Sample Branch Network & Connections (Graph with Adjacency List)
    branch_graph.add_connection("Main Branch", "City Center Branch")
    branch_graph.add_connection("City Center Branch", "North Plaza Branch")
    branch_graph.add_connection("City Center Branch", "South Metro Branch")
    branch_graph.add_connection("North Plaza Branch", "East Coast Branch")
    branch_graph.add_connection("South Metro Branch", "Airport Hub Branch")
    branch_graph.add_connection("East Coast Branch", "Airport Hub Branch")

    # 6. Sample Customer Priority Requests (Phase 4)
    priority_service.add_customer("Ramesh Gupta", "101", 3, "Senior Citizen Desk")
    priority_service.add_customer("Anita Roy", "104", 5, "Emergency Demand Draft")
    priority_service.add_customer("Sunil Mehta", "106", 2, "General Banking")
    priority_service.add_customer("Deepa Verma", "108", 5, "Forex Counter Inquiry")


# Load the initial data
load_sample_data()


# =============================================================
# ROUTE 1: HOME PAGE
# =============================================================
@app.route('/')
def home():
    return render_template('index.html')


# =============================================================
# ROUTE 2: CUSTOMER MANAGEMENT
# =============================================================
@app.route('/customers', methods=['GET', 'POST'])
def customers_page():
    # Read search parameters
    search_query = request.values.get('search', '').strip()
    search_method = request.values.get('search_method', 'linear').strip()

    # Read sort parameters
    sort_by = request.values.get('sort_by', '').strip()
    sort_method = request.values.get('sort_method', 'merge').strip()

    # Retrieve all current customer records from Linked List
    all_customers = customer_list.display()

    searched = False
    sorted_active = False
    comparisons = None
    linear_comps = None
    binary_comps = None
    displayed_customers = list(all_customers)

    # 1. Searching Workflow
    if search_query:
        searched = True

        # Calculate comparisons for both search methods for practical comparison
        linear_results, linear_comps = linear_search(all_customers, search_query)
        binary_results, binary_comps = binary_search(all_customers, search_query)

        if search_method == 'binary':
            displayed_customers = binary_results
            comparisons = binary_comps
        else:
            displayed_customers = linear_results
            comparisons = linear_comps

    # 2. Sorting Workflow (operates on a copy to protect original linked list)
    elif sort_by:
        sorted_active = True
        records_to_sort = [dict(c) for c in all_customers]

        if sort_method == 'quick':
            displayed_customers = quick_sort(records_to_sort, sort_by)
        else:
            displayed_customers = merge_sort(records_to_sort, sort_by)

    # Clean display labels
    sort_by_display = {
        'account_number': 'Account Number',
        'name': 'Customer Name',
        'balance': 'Balance'
    }.get(sort_by, sort_by)

    sort_method_display = {
        'merge': 'Merge Sort',
        'quick': 'Quick Sort'
    }.get(sort_method, sort_method)

    search_method_display = {
        'linear': 'Linear Search',
        'binary': 'Binary Search'
    }.get(search_method, search_method)

    return render_template(
        'customers.html',
        customers=displayed_customers,
        total_accounts=len(all_customers),
        searched=searched,
        search_query=search_query,
        search_method=search_method,
        search_method_display=search_method_display,
        comparisons=comparisons,
        linear_comps=linear_comps,
        binary_comps=binary_comps,
        sorted_active=sorted_active,
        sort_by=sort_by,
        sort_by_display=sort_by_display,
        sort_method=sort_method,
        sort_method_display=sort_method_display
    )


@app.route('/customers/search', methods=['POST'])
def search_customer():
    query = request.form.get('search', '').strip()
    method = request.form.get('search_method', 'linear').strip()
    if not query:
        flash("Please enter an account number or customer name to search.", "warning")
        return redirect(url_for('customers_page'))
    return redirect(url_for('customers_page', search=query, search_method=method))


@app.route('/customers/sort', methods=['POST'])
def sort_customers():
    sort_by = request.form.get('sort_by', '').strip()
    method = request.form.get('sort_method', 'merge').strip()
    return redirect(url_for('customers_page', sort_by=sort_by, sort_method=method))


@app.route('/customers/add', methods=['POST'])
def add_customer():
    account_number = request.form.get('account_number', '').strip()
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    account_type = request.form.get('account_type', 'Savings').strip()
    balance = request.form.get('balance', '0').strip()

    # Basic Validation
    if not account_number or not name or not phone or not balance:
        flash("All fields are required to add a customer.", "error")
        return redirect(url_for('customers_page'))

    # Check for duplicate account number
    if customer_list.find(account_number) is not None:
        flash(f"Account Number {account_number} already exists. Please use a unique number.", "error")
        return redirect(url_for('customers_page'))

    try:
        balance_float = float(balance)
    except ValueError:
        flash("Balance must be a valid number.", "error")
        return redirect(url_for('customers_page'))

    customer_data = {
        "account_number": account_number,
        "name": name,
        "phone": phone,
        "account_type": account_type,
        "balance": balance_float
    }

    # Add to Linked List and BST
    customer_list.insert(customer_data)
    account_bst.insert(customer_data)

    flash(f"Customer '{name}' (Account: {account_number}) added successfully.", "success")
    return redirect(url_for('customers_page'))


@app.route('/customers/delete', methods=['POST'])
def delete_customer():
    account_number = request.form.get('account_number', '').strip()
    if not account_number:
        flash("Please provide an Account Number to delete.", "error")
        return redirect(url_for('customers_page'))

    success, message = customer_list.delete(account_number)
    if success:
        account_bst.delete(account_number)
        flash(message, "success")
    else:
        flash(message, "error")

    return redirect(url_for('customers_page'))


# =============================================================
# ROUTE 3: BANK TOKEN SYSTEM (PHASE 1)
# =============================================================
@app.route('/queue')
def queue_page():
    global token_counter
    next_token = f"T-{token_counter}"
    waiting_customers = bank_queue.display()
    return render_template('queue.html', queue=waiting_customers, next_token=next_token)


@app.route('/queue/add', methods=['POST'])
def add_to_queue():
    global token_counter
    name = request.form.get('name', '').strip()
    service = request.form.get('service', 'General Banking').strip()
    token_number = request.form.get('token_number', '').strip()

    if not name:
        flash("Customer Name is required to issue a token.", "error")
        return redirect(url_for('queue_page'))

    if not token_number:
        token_number = f"T-{token_counter}"
        token_counter += 1
    else:
        token_counter += 1

    queue_entry = {
        "token_number": token_number,
        "name": name,
        "service": service
    }

    bank_queue.enqueue(queue_entry)
    flash(f"Token '{token_number}' issued for customer '{name}'.", "success")
    return redirect(url_for('queue_page'))


@app.route('/queue/serve', methods=['POST'])
def serve_customer():
    served = bank_queue.dequeue()
    if served:
        flash(f"Customer '{served['name']}' (Token: {served['token_number']}) was served.", "success")
    else:
        flash("No customers are currently waiting to be served.", "warning")

    return redirect(url_for('queue_page'))


# =============================================================
# ROUTE 4: RECENT TRANSACTIONS (PHASE 1)
# =============================================================
@app.route('/transactions')
def transactions_page():
    recent_transactions = transaction_stack.display()
    return render_template('transactions.html', transactions=recent_transactions)


@app.route('/transactions/add', methods=['POST'])
def add_transaction():
    account_number = request.form.get('account_number', '').strip()
    txn_type = request.form.get('type', 'Deposit').strip()
    amount = request.form.get('amount', '').strip()

    if not account_number or not amount:
        flash("Account Number and Amount are required.", "error")
        return redirect(url_for('transactions_page'))

    try:
        amount_float = float(amount)
        if amount_float <= 0:
            flash("Amount must be greater than zero.", "error")
            return redirect(url_for('transactions_page'))
    except ValueError:
        flash("Amount must be a valid number.", "error")
        return redirect(url_for('transactions_page'))

    current_time = datetime.now().strftime("%I:%M %p")
    transaction_data = {
        "account_number": account_number,
        "type": txn_type,
        "amount": amount_float,
        "time": current_time
    }

    transaction_stack.push(transaction_data)
    flash(f"Transaction recorded: {txn_type} of ₹{amount_float:,.2f} for Account {account_number}.", "success")
    return redirect(url_for('transactions_page'))


@app.route('/transactions/pop', methods=['POST'])
def pop_transaction():
    popped = transaction_stack.pop()
    if popped:
        flash(f"Latest transaction removed: {popped['type']} of ₹{popped['amount']:,.2f} for Account {popped['account_number']}.", "success")
    else:
        flash("No recent transactions to remove.", "warning")

    return redirect(url_for('transactions_page'))


# =============================================================
# ROUTE 5: EXPRESSION CHECKER (PHASE 1)
# =============================================================
@app.route('/expression', methods=['GET', 'POST'])
def expression_page():
    result = None
    expression_text = ""
    is_balanced = None

    if request.method == 'POST':
        expression_text = request.form.get('expression', '').strip()
        if expression_text:
            is_balanced, result = check_balanced_expression(expression_text)
        else:
            flash("Please enter an expression to check.", "error")

    return render_template(
        'expression.html',
        expression=expression_text,
        result=result,
        is_balanced=is_balanced
    )


# =============================================================
# ROUTE 6: BANK STRUCTURE (PHASE 2 - BINARY TREE)
# =============================================================
@app.route('/structure')
def structure_page():
    structure_list = bank_tree.display_structure()
    all_units = bank_tree.get_all_units()
    # Retrieve all 3 tree traversals from backend
    preorder_list = bank_tree.preorder()
    inorder_list = bank_tree.inorder()
    postorder_list = bank_tree.postorder()
    return render_template(
        'structure.html',
        structure=structure_list,
        units=all_units,
        preorder_list=preorder_list,
        inorder_list=inorder_list,
        postorder_list=postorder_list
    )


@app.route('/structure/add', methods=['POST'])
def add_structure_unit():
    name = request.form.get('name', '').strip()
    unit_type = request.form.get('unit_type', 'Branch').strip()
    parent_name = request.form.get('parent_name', '').strip()
    position = request.form.get('position', 'left').strip()

    if not name:
        flash("Unit/Branch name is required.", "error")
        return redirect(url_for('structure_page'))

    # Check for duplicate unit name
    if bank_tree.find(bank_tree.root, name) is not None:
        flash(f"A bank unit with name '{name}' already exists.", "error")
        return redirect(url_for('structure_page'))

    success, message = bank_tree.insert(name, unit_type, parent_name if parent_name else None, position)
    if success:
        flash(message, "success")
    else:
        flash(message, "error")

    return redirect(url_for('structure_page'))


# =============================================================
# ROUTE 7: ACCOUNT SEARCH (PHASE 2 - BINARY SEARCH TREE)
# =============================================================
@app.route('/search', methods=['GET', 'POST'])
def search_page():
    searched = False
    customer = None
    account_number = ""

    if request.method == 'POST':
        searched = True
        account_number = request.form.get('account_number', '').strip()

        if not account_number:
            flash("Please enter an Account Number to search.", "error")
            return render_template('search.html', searched=False, customer=None, account_number="")

        # Perform BST Search in backend
        customer = account_bst.search(account_number)

    return render_template(
        'search.html',
        searched=searched,
        customer=customer,
        account_number=account_number
    )


# =============================================================
# ROUTE 8: BRANCH CONNECTIONS (PHASE 2 - GRAPH ADJACENCY LIST)
# =============================================================
@app.route('/branches')
def branches_page():
    connections = branch_graph.get_all_connections()
    all_branches = branch_graph.get_branches()
    return render_template('branches.html', connections=connections, branches=all_branches)


@app.route('/branches/add', methods=['POST'])
def add_branch_connection():
    from_branch = request.form.get('from_branch', '').strip()
    to_branch = request.form.get('to_branch', '').strip()

    if not from_branch or not to_branch:
        flash("Both From Branch and To Branch are required.", "error")
        return redirect(url_for('branches_page'))

    success, message = branch_graph.add_connection(from_branch, to_branch)
    if success:
        flash(message, "success")
    else:
        flash(message, "error")

    return redirect(url_for('branches_page'))


# =============================================================
# ROUTE 9: FIND ROUTE (PHASE 2 - GRAPH BFS TRAVERSAL)
# =============================================================
@app.route('/route', methods=['GET', 'POST'])
def route_page():
    all_branches = branch_graph.get_branches()
    searched = False
    start_branch = ""
    destination_branch = ""
    route = None

    if request.method == 'POST':
        searched = True
        start_branch = request.form.get('start_branch', '').strip()
        destination_branch = request.form.get('destination_branch', '').strip()

        if not start_branch or not destination_branch:
            flash("Please select both Start and Destination branches.", "error")
            return render_template('route.html', searched=False, branches=all_branches)

        # Run BFS route finder in backend
        route = branch_graph.find_route_bfs(start_branch, destination_branch)

    return render_template(
        'route.html',
        searched=searched,
        start_branch=start_branch,
        destination_branch=destination_branch,
        route=route,
        branches=all_branches
    )


# =============================================================
# ROUTE 10: CUSTOMER PRIORITY SERVICE (PHASE 4 - GREEDY ALGORITHM)
# =============================================================
@app.route('/priority')
def priority_page():
    waiting_customers = priority_service.get_waiting_customers()
    last_served = priority_service.get_last_served()
    return render_template(
        'priority.html',
        waiting_customers=waiting_customers,
        last_served=last_served
    )


@app.route('/priority/add', methods=['POST'])
def add_priority_customer():
    name = request.form.get('name', '').strip()
    identifier = request.form.get('identifier', '').strip()
    priority = request.form.get('priority', '').strip()
    service = request.form.get('service', 'General Banking').strip()

    success, message = priority_service.add_customer(name, identifier, priority, service)
    if success:
        flash(message, "success")
    else:
        flash(message, "error")

    return redirect(url_for('priority_page'))


@app.route('/priority/select', methods=['POST'])
def select_next_customer():
    customer, message = priority_service.select_next_customer()
    if customer:
        flash(message, "success")
    else:
        flash(message, "warning")

    return redirect(url_for('priority_page'))


@app.route('/priority/reset', methods=['POST'])
def reset_priority_list():
    _, message = priority_service.reset()
    flash(message, "success")
    return redirect(url_for('priority_page'))


# Run the application
if __name__ == '__main__':
    print("==================================================")
    print("SEVA KENDRA BANK")
    print("Running Web Application on http://127.0.0.1:5000/")
    print("==================================================")
    app.run(debug=True, host='127.0.0.1', port=5000)
