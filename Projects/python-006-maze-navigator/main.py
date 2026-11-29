from collections import deque
def solve(grid):
    if not grid or any(len(row)!=len(grid[0])for row in grid):raise ValueError('Use a nonempty rectangular maze.')
    starts=[(r,c)for r,row in enumerate(grid)for c,x in enumerate(row)if x=='S'];goals=[(r,c)for r,row in enumerate(grid)for c,x in enumerate(row)if x=='G']
    if len(starts)!=1 or len(goals)!=1:raise ValueError('The maze needs one S and one G.')
    start,goal=starts[0],goals[0];queue=deque([start]);parent={start:None}
    while queue:
        here=queue.popleft()
        if here==goal:
            path=[]
            while here is not None:path.append(here);here=parent[here]
            return path[::-1]
        r,c=here
        for dr,dc in [(0,1),(1,0),(0,-1),(-1,0)]:
            nxt=(r+dr,c+dc)
            if 0<=nxt[0]<len(grid)and 0<=nxt[1]<len(grid[0])and grid[nxt[0]][nxt[1]]!='#'and nxt not in parent:parent[nxt]=here;queue.append(nxt)
    return None
def main():
    grid=['#########','#S  #   #','### # # #','#   # #G#','# ### # #','#     # #','#########'];path=solve(grid)
    if path is None:print('No route reaches the goal.');return
    cells=[list(row)for row in grid]
    for r,c in path[1:-1]:cells[r][c]='·'
    print('\n'.join(''.join(row)for row in cells));print(f'Route length: {len(path)-1} moves')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
