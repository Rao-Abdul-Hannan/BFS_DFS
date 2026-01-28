#BFS
def bfs (graph, start, goal):
    queue = []
    visited = [False for _ in range(len(graph))]
    parent = {start: None}
    queue.append(start)
    visited[start] = True
    
    while queue:
        node = queue.pop(0)
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for neighbor in graph[node]:
            if not visited[neighbor]:
                queue.append(neighbor)
                parent[neighbor] = node
        visited[node] = True
    
    return None

graph = {
    0: [1, 2, 3], 
    1: [0, 2], 
    2: [0, 1, 4], 
    3: [0], 
    4: [2]
    }

path = bfs(graph, 0, 3)
print("Path:", path)


#DFS
def dfs(graph, start, goal):
    stack = []
    visited = [False for _ in range(len(graph))]
    parent = {start: None}
    stack.append(start)
    visited[start] = True
    
    while stack:
        node = stack.pop()
        
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        
        for neighbor in graph[node]:
            if not visited[neighbor]:
                stack.append(neighbor)
                parent[neighbor] = node
        visited[node] = True

graph = {
    0: [1, 2, 3], 
    1: [0, 2], 
    2: [0, 1, 4], 
    3: [0], 
    4: [2]
    }

path = dfs(graph, 0, 3)
print ("Path:", path)