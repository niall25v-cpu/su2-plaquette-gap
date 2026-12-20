"""Small combinatorial checks for the homogeneous spatial lattice."""
from itertools import product
from collections import Counter
def step(x, direction):
    return tuple(y+int(abs(direction)==i)*(1 if direction>0 else -1) for i,y in enumerate(x,1))
def edge(u,v):
    return tuple(sorted((u,v)))
def block(e):
    u,v=e
    ans={e}
    for k in [-3,-2,-1,1,2,3]:
        if u[abs(k)-1]==v[abs(k)-1]:
            s,t=step(u,k),step(v,k)
            ans|={edge(u,s),edge(v,t),edge(s,t)}
    return ans
def sizes():
    lengths=Counter()
    for dirs in product([-3,-2,-1,1,2,3],repeat=3):
        path=[(0,0,0),(1,0,0)]
        for d in dirs: path.append(step(path[-1],d))
        S={edge(u,v) for u,v in zip(path,path[1:])}
        if len(S)!=4: continue
        size=len(set.union(*(block(e) for e in S)))
        lengths[(size,path[0]==path[-1])]+=1
    return lengths
def squares(e):
    u,v=e
    return {frozenset((u,v,step(u,k),step(v,k))) for k in (-3,-2,-1,1,2,3)
            if u[abs(k)-1]==v[abs(k)-1]}

if __name__ == '__main__':
    S=block(edge((0,0,0),(1,0,0)))
    counts=Counter(Counter(s for e in S for s in squares(e)).values())
    tally=sizes()
    if len(S)!=13 or counts!={1:20,2:8,4:4}:
        raise ValueError(counts)
    if tally!={(32,True):4,(33,False):24,(34,False):36,(36,False):48,
               (38,False):12,(40,False):1}:
        raise ValueError(tally)
    print("Touching plaquettes by link overlap", sorted(counts.items()))
    print("Four-edge trails by (block cover size, closed)", sorted(tally.items()))
