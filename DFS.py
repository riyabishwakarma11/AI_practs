def dfs(graph, node, visited):

    visited[node] = 1
    print(node, end=" -> ")

    for neighbor in graph[node]:
            if visited[neighbor] == 0:
                dfs(graph, neighbor, visited)



graph = {
    'S':['A', 'G'],
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D', 'G'],
    'D': ['G'],
    'G': []
    }

bit_vector = {'S':0, 'A':0, 'B':0, 'C':0, 'D':0, 'G':0}

dfs(graph, 'S', bit_vector)

//S -> A -> B -> D -> G -> C -> 
                
            
        
