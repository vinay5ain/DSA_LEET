class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        """
        Sort items respecting both group constraints and dependency constraints.
      
        Args:
            n: Number of items
            m: Number of groups (excluding items with no group)
            group: List where group[i] is the group of item i (-1 means no group)
            beforeItems: List where beforeItems[i] contains items that must come before item i
      
        Returns:
            A valid ordering of items, or empty list if impossible
        """
      
        def topological_sort(in_degree: List[int], adjacency_list: List[List[int]], nodes: List[int]) -> List[int]:
            """
            Perform topological sort on given nodes using Kahn's algorithm.
          
            Args:
                in_degree: In-degree count for each node
                adjacency_list: Adjacency list representation of the graph
                nodes: List of nodes to sort
          
            Returns:
                Sorted order of nodes, or empty list if cycle detected
            """
            # Initialize queue with nodes having zero in-degree
            queue = deque(node for node in nodes if in_degree[node] == 0)
            sorted_result = []
          
            while queue:
                current_node = queue.popleft()
                sorted_result.append(current_node)
              
                # Process all neighbors of current node
                for neighbor in adjacency_list[current_node]:
                    in_degree[neighbor] -= 1
                    if in_degree[neighbor] == 0:
                        queue.append(neighbor)
          
            # Return result only if all nodes were processed (no cycle)
            return sorted_result if len(sorted_result) == len(nodes) else []
      
        # Assign unique group IDs to items without a group (-1)
        next_group_id = m
        groups_to_items = [[] for _ in range(n + m)]  # Map group ID to its items
      
        for item_id, group_id in enumerate(group):
            if group_id == -1:
                # Assign new group ID for ungrouped item
                group[item_id] = next_group_id
                next_group_id += 1
            groups_to_items[group[item_id]].append(item_id)
      
        # Initialize degree and graph structures for both items and groups
        item_in_degree = [0] * n
        group_in_degree = [0] * (n + m)
        item_adjacency = [[] for _ in range(n)]
        group_adjacency = [[] for _ in range(n + m)]
      
        # Build dependency graphs
        for current_item, current_group in enumerate(group):
            for prerequisite_item in beforeItems[current_item]:
                prerequisite_group = group[prerequisite_item]
              
                if current_group == prerequisite_group:
                    # Same group: add item-level dependency
                    item_in_degree[current_item] += 1
                    item_adjacency[prerequisite_item].append(current_item)
                else:
                    # Different groups: add group-level dependency
                    group_in_degree[current_group] += 1
                    group_adjacency[prerequisite_group].append(current_group)
      
        # Sort groups topologically
        sorted_groups = topological_sort(group_in_degree, group_adjacency, list(range(n + m)))
        if not sorted_groups:
            return []  # Cycle detected in group dependencies
      
        # Process each group and sort items within it
        final_result = []
        for group_id in sorted_groups:
            items_in_group = groups_to_items[group_id]
            sorted_items = topological_sort(item_in_degree, item_adjacency, items_in_group)
          
            # Check if all items in the group were successfully sorted
            if len(items_in_group) != len(sorted_items):
                return []  # Cycle detected in item dependencies
          
            final_result.extend(sorted_items)
      
        return final_result
