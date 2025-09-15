# Problem: Implement the Breadth-First Search (BFS), Depth-First Search (DFS) 
# and Greedy Best-First Search (GBFS) algorithms on the graph from Figure 1 in hw1.pdf.


# Instructions:
# 1. Represent the graph from Figure 1 in any format (e.g. adjacency matrix, adjacency list).
# 2. Each function should take in the starting node as a string. Assume the search is being performed on
#    the graph from Figure 1.
#    It should return a list of all node labels (strings) that were expanded in the order they where expanded.
#    If there is a tie for which node is expanded next, expand the one that comes first in the alphabet.
# 3. You should only modify the graph representation and the function body below where indicated.
# 4. Do not modify the function signature or provided test cases. You may add helper functions. 
# 5. Upload the completed homework to Gradescope, it must be named 'hw1.py'.

# Examples:
#     The test cases below call each search function on node 'S' and node 'A'
# -----------------------------

from collections import deque
import heapq
#The Graph represented as an adj_list
adj_list = {
    'A': [('B', 4), ('E', 1)],
    'B': [('A', 4), ('C', 2), ('F', 2)],
    'C': [('B', 2), ('H', 4), ('S', 3)],
    'D': [('L', 8), ('S', 2)],
    'E': [('A', 1), ('F', 3), ('I', 6)],
    'F': [('B', 2), ('E', 3), ('J', 6), ('K', 4)],
    'G': [('M', 4), ('N', 4), ('Q', 10)],
    'H': [('C', 4), ('K', 3), ('L', 7)],
    'I': [('E', 6), ('J', 1), ('M', 5)],
    'J': [('F', 6), ('I', 1), ('K', 3), ('N', 3)],
    'K': [('F', 4), ('H', 3), ('J', 3), ('L', 9), ('P', 3)],
    'L': [('D', 8), ('H', 7), ('K', 9), ('Q', 10)],
    'M': [('G', 4), ('I', 5)],
    'N': [('G', 4), ('J', 3), ('P', 2)],
    'P': [('K', 3), ('N', 2)],
    'Q': [('G', 10), ('L', 10)],
    'S': [('C', 3), ('D', 2)]
}

h = {
    'S': 17, 'A': 10, 'B': 9,  'C': 16, 'D': 21,
    'E': 13, 'F': 9,  'G': 0,  'H': 12, 'I': 9,
    'J': 5,  'K': 8,  'L': 18, 'M': 3,  'N': 4,
    'P': 6,  'Q': 9
}

def BFS(start: str) -> list:
    target = "G"
    if start == target:
        return [start]
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        
        for neighbor, _ in adj_list[current]:
            if neighbor not in visited:
                if neighbor == target:
                    order.append(neighbor)
                    return order
                visited.add(neighbor)
                queue.append(neighbor)
    
    return order
    # END: Your code here


def DFS(start: str) -> list:
    target = "G"
    if start == target:
        return [start]
    visited = []
    order = []
    stack = [start]

    while stack: 
        current = stack.pop()
        if current not in visited:
            order.append(current)
            visited.append(current)
        
        if current == target: 
            return order
        
        for neighbor, _ in reversed(adj_list[current]):
            if neighbor not in visited:
                stack.append(neighbor)

    return order
    # END: Your code here


def GBFS(start: str) -> list:
    # START: Your code here
    target = "G"
    order = []
    visited = set([start])
    counter = 0 #Serves as a tie break in case

    heap = [(h[start], counter, start)]
    counter += 1 

    while heap:
        _, _, current_node = heapq.heappop(heap)
        order.append(current_node)

        if current_node == target:
            return order
        
        for neighbor, _ in adj_list[current_node]:
            if neighbor not in visited: 
                visited.add(neighbor)
                heapq.heappush(heap, (h[neighbor], counter, neighbor))
                counter += 1

    return order #Here in case no target was found, we will return whatever was visited
    # END: Your code here



# test cases - DO NOT MODIFY THESE
def run_tests():
    # Test case 1: BFS starting from node 'A'
    assert BFS('A') == ['A', 'B', 'E', 'C', 'F', 'I', 'H', 'S', 'J', 'K', 'M', 'G'], "Test case 1 failed"
    
    # Test case 2: BFS starting from node 'S'
    assert BFS('S') == ['S', 'C', 'D', 'B', 'H', 'L', 'A', 'F', 'K', 'Q', 'G'], "Test case 2 failed"

    # Test case 3: DFS starting from node 'A'
    assert DFS('A') == ['A', 'B', 'C', 'H', 'K', 'F', 'E', 'I', 'J', 'N', 'G'], "Test case 3 failed"
    
    # Test case 4: DFS starting from node 'S'
    assert DFS('S') == ['S', 'C', 'B', 'A', 'E', 'F', 'J', 'I', 'M', 'G'], "Test case 4 failed"

    # Test case 5: GBFS starting from node 'A'
    assert GBFS('A') == ['A', 'B', 'F', 'J', 'N', 'G'], "Test case 5 failed"
    
    # Test case 6: GBFS starting from node 'S'
    assert GBFS('S') == ['S', 'C', 'B', 'F', 'J', 'N', 'G'], "Test case 6 failed"

    
    
    print("All test cases passed!")

if __name__ == '__main__':
    run_tests()
