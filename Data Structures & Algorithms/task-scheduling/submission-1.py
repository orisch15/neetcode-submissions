class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cMap = {}
        for t in tasks:
            cMap[t] = cMap.get(t, 0) + 1
        # queue for the cooled down tasks
        que = deque() # [-cnt, time to realse]
        # max heap for the ready to do element, by number of tasks in cMap
        maxHeap = [-cnt for cnt in cMap.values()]
        heapq.heapify(maxHeap)

        time = 0
        while maxHeap or que:
            time += 1
            if que and que[0][1] == time:
                minusCnt, ttr = que.popleft()
                heapq.heappush(maxHeap, minusCnt)    
            if not maxHeap:
                continue
            # the (minus) count of the preformed task
            taskCnt = heapq.heappop(maxHeap) 
            # add it to the que + 1, ad the time to relese
            if taskCnt + 1 != 0:
                que.append([taskCnt + 1, time + n + 1])
        
        return time
            



        





