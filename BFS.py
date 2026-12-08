def bfs(graph, start_node, visited):

    q = [None] * 10
    head = 0
    tail = 0

    q[tail] = start_node
    tail += 1

    while head<tail:
        path = q[head]
        head += 1
        print(path, end=" -> ")

        for neighbor in graph[path]:
            if visited[neighbor] == 0:
                q[tail] = neighbor
                visited[neighbor] = 1
                tail += 1



graph = {
    'S':['A', 'G'],
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D', 'G'],
    'D': ['G'],
    'G': []
    }

bit_vector = {'S':0, 'A':0, 'B':0, 'C':0, 'D':0, 'G':0}

bfs(graph, 'S', bit_vector)
                
//S -> A -> G -> B -> C -> D ->           
        
