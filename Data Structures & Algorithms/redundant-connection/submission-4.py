class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        n = len(edges)

        parent = list(range(n+1))
        rank = [0] * (n+1)
        
        def find(a):
            if parent[a] != a:
                parent[a] = find(parent[a])
            return parent[a]
        
        def union(a, b):
            ra, rb = find(a),find(b)

            if ra == rb:
                return False
            
            if rank[ra] > rank[rb]:
                parent[rb] = a
            elif rank[ra] < rank[rb]:
                parent[ra] = b
            else:
                parent[rb] = a 
                rank[ra] += 1

            return True

        for i, j in edges:
            if not union(i, j):
                return [i,j]
        
        return []
