


class Graph:
    def __init__(self):
       
        self.adj_list = {}

    # -------------------------------------------------------------
    # 1. ADD BRANCH
    # Adds a new branch to the network if it doesn't already exist.
    # -------------------------------------------------------------
    def add_branch(self, branch_name):
        branch_name = branch_name.strip()
        if branch_name and branch_name not in self.adj_list:
            self.adj_list[branch_name] = []
            return True
        return False

    
    def add_connection(self, from_branch, to_branch, bidirectional=True):
        from_branch = from_branch.strip()
        to_branch = to_branch.strip()

        if not from_branch or not to_branch:
            return False, "Both branch names are required."

        if from_branch.lower() == to_branch.lower():
            return False, "A branch cannot be connected to itself."

    
        self.add_branch(from_branch)
        self.add_branch(to_branch)

        
        if to_branch in self.adj_list[from_branch]:
            return False, f"Connection between '{from_branch}' and '{to_branch}' already exists."

        self.adj_list[from_branch].append(to_branch)

     
        if bidirectional:
            if from_branch not in self.adj_list[to_branch]:
                self.adj_list[to_branch].append(from_branch)

        return True, f"Connection established between '{from_branch}' and '{to_branch}'."

    def get_branches(self):
        return sorted(list(self.adj_list.keys()))

    
    def get_all_connections(self):
        connections = []
        seen = set()

        for branch in sorted(self.adj_list.keys()):
            for neighbor in sorted(self.adj_list[branch]):
               
                pair = tuple(sorted([branch, neighbor]))
                if pair not in seen:
                    seen.add(pair)
                    connections.append({
                        "from": branch,
                        "to": neighbor
                    })
        return connections

    
    def find_route_bfs(self, start_branch, destination_branch):
        start_branch = start_branch.strip()
        destination_branch = destination_branch.strip()

        # Check if both branches exist in the network
        if start_branch not in self.adj_list or destination_branch not in self.adj_list:
            return None

        # If start and destination are the same branch
        if start_branch.lower() == destination_branch.lower():
            return [start_branch]

        # BFS Queue stores paths: initially [[start_branch]]
        queue = [[start_branch]]
        visited = set([start_branch])

        while len(queue) > 0:
            # Dequeue the first path from the queue (FIFO)
            current_path = queue.pop(0)
            current_branch = current_path[-1]

            # If destination branch is reached, return complete route
            if current_branch.lower() == destination_branch.lower():
                return current_path

            # Explore all connected neighboring branches
            for neighbor in self.adj_list.get(current_branch, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = list(current_path)
                    new_path.append(neighbor)
                    queue.append(new_path)

        # No connected route found between the two branches
        return None
