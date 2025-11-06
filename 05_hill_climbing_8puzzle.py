# Usage: run and input 9 numbers (0 for blank) or use default scramble
import heapq, random

GOAL = (1,2,3,4,5,6,7,8,0)

def manhattan(state):
    s=0
    for i,val in enumerate(state):
        if val==0: continue
        goal_pos = ((val-1)//3, (val-1)%3)
        cur_pos = (i//3, i%3)
        s += abs(goal_pos[0]-cur_pos[0]) + abs(goal_pos[1]-cur_pos[1])
    return s

def neighbors(state):
    idx = state.index(0)
    r,c = idx//3, idx%3
    moves=[]
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        if 0<=nr<3 and 0<=nc<3:
            ni = nr*3+nc
            lst = list(state)
            lst[idx], lst[ni] = lst[ni], lst[idx]
            moves.append(tuple(lst))
    return moves

def hill_climb(start, max_iters=1000):
    current = start
    cur_h = manhattan(current)
    for it in range(max_iters):
        neighs = neighbors(current)
        best = min(neighs, key=manhattan)
        best_h = manhattan(best)
        if best_h >= cur_h:
            return current, cur_h, it
        current, cur_h = best, best_h
    return current, cur_h, max_iters

if __name__ == "__main__":
    s = input("Enter 9 numbers or leave empty for random scramble: ").strip()
    if s:
        lst = tuple(int(x) for x in s.split())
    else:
        lst = list(GOAL)
        for _ in range(20):
            lst = list(random.choice(neighbors(tuple(lst))))
        lst = tuple(lst)
    final, h, iters = hill_climb(lst)
    print("Start:", lst)
    print("Result:", final, "heuristic:", h, "iterations:", iters)
