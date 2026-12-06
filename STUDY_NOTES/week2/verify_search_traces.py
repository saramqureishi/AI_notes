"""Verify every hand trace in the search exam notes. Goal test on expansion (when popped)."""
import heapq

def graph(edges):
    g = {}
    for a, b, c in edges:
        g.setdefault(a, {})[b] = c
        g.setdefault(b, {})[a] = c
    return g

def bfs(G, s, goal):
    q, parent, explored, log = [s], {s: None}, [], []
    while q:
        n = q.pop(0); explored.append(n)
        if n == goal: break
        for m in sorted(G[n]):
            if m not in parent:
                parent[m] = n; q.append(m)
        log.append((n, list(q)))
    return path(parent, goal), log

def dfs(G, s, goal, check_frontier=True):
    st, parent, explored, log = [s], {s: None}, set(), []
    while st:
        n = st.pop()
        if n in explored: continue
        explored.add(n)
        if n == goal: break
        for m in sorted(G[n], reverse=True):  # push reverse so smallest is on top
            if m in explored: continue
            if check_frontier and m in st: continue
            parent[m] = n; st.append(m)
        log.append((n, list(st)))
    return path(parent, goal), log

def best_first(G, s, goal, h=None, use_g=True, reopen=False):
    h = h or {}
    g = {s: 0}; parent = {s: None}; explored = set(); pq = [(h.get(s, 0), s)]; log = []
    while pq:
        f, n = heapq.heappop(pq)
        if n in explored: continue
        explored.add(n)
        if n == goal: break
        for m, c in G[n].items():
            ng = g[n] + c
            if m in explored and not (reopen and ng < g[m]): continue
            if m not in g or ng < g[m]:
                if m in explored: explored.discard(m)
                g[m] = ng; parent[m] = n
                key = (ng if use_g else 0) + h.get(m, 0)
                heapq.heappush(pq, (key, m))
        log.append((n, sorted((k, x) for k, x in pq if x not in explored)))
    return path(parent, goal), g.get(goal), log

def path(parent, goal):
    p, n = [], goal
    while n is not None: p.append(n); n = parent[n]
    return p[::-1]

def cost(G, p): return sum(G[a][b] for a, b in zip(p, p[1:]))

six = graph([(1,2,7),(1,3,9),(1,6,14),(2,3,10),(2,4,15),(3,4,11),(3,6,2),(4,5,6),(5,6,9)])
h6 = {1:18,2:12,3:5,4:6,5:0,6:9}
six2 = graph([(1,2,7),(1,3,9),(1,6,14),(2,3,10),(2,4,15),(3,4,9),(3,6,2),(4,5,1),(5,6,9)])
for name, G in [("6-city", six), ("6-city modified", six2)]:
    print("=====", name)
    p, log = bfs(G, 1, 5); print("BFS", p, cost(G, p), log)
    p, log = dfs(G, 1, 5); print("DFS", p, cost(G, p), log)
    p, log = dfs(G, 1, 5, False); print("DFS(no frontier check)", p, cost(G, p))
    p, c, log = best_first(G, 1, 5); print("UCS", p, c, log)
p, c, log = best_first(six, 1, 5, h6); print("A* 6-city", p, c, log)

rom = graph([("Arad","Zerind",75),("Arad","Sibiu",140),("Arad","Timisoara",118),("Zerind","Oradea",71),
 ("Oradea","Sibiu",151),("Timisoara","Lugoj",111),("Lugoj","Mehadia",70),("Mehadia","Dobreta",75),
 ("Dobreta","Craiova",120),("Craiova","Rimnicu",146),("Craiova","Pitesti",138),("Sibiu","Fagaras",99),
 ("Sibiu","Rimnicu",80),("Rimnicu","Pitesti",97),("Fagaras","Bucharest",211),("Pitesti","Bucharest",101),
 ("Bucharest","Giurgiu",90),("Bucharest","Urziceni",85)])
hr = dict(Arad=366,Bucharest=0,Craiova=160,Dobreta=242,Fagaras=176,Giurgiu=77,Lugoj=244,Mehadia=241,
 Oradea=380,Pitesti=98,Rimnicu=193,Sibiu=253,Timisoara=329,Urziceni=80,Zerind=374)
p, c, log = best_first(rom, "Arad", "Bucharest", hr, use_g=False); print("Greedy Romania", p, cost(rom,p), log)
p, c, log = best_first(rom, "Arad", "Bucharest", hr); print("A* Romania", p, c, log)

sg = graph([("S","A",1),("S","B",1),("A","C",1),("B","C",10),("C","G",20)])
hsg = dict(S=0, A=20, B=0, C=0, G=0)
print("A* S-G no reopen", best_first(sg, "S", "G", hsg))
print("A* S-G reopen", best_first(sg, "S", "G", hsg, reopen=True))

sib = graph([("Sibiu","Fagaras",99),("Sibiu","Rimnicu",80),("Rimnicu","Pitesti",97),
 ("Pitesti","Bucharest",101),("Fagaras","Bucharest",211)])
hs = dict(Bucharest=0, Fagaras=178, Pitesti=98, Rimnicu=193, Sibiu=253)
p, log = bfs(sib, "Sibiu", "Bucharest"); print("Sibiu BFS", p, cost(sib,p), log)
p, log = dfs(sib, "Sibiu", "Bucharest"); print("Sibiu DFS", p, cost(sib,p), log)
print("Sibiu UCS", best_first(sib, "Sibiu", "Bucharest"))
print("Sibiu A*", best_first(sib, "Sibiu", "Bucharest", hs))
