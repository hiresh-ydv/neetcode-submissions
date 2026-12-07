class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n=len(speed)
        stack=[]

        cars = sorted(zip(position, speed))  # sort by first element
        #cars[i][0]=position
        #cars[i][1]=speed

        time = []
        for i in range(n):
            time.append((target-cars[i][0])/cars[i][1])

        for i in range(n-1,-1,-1):
            curr=time[i]
            if len(stack)==0:
                stack.append(time[i])
                continue
            next=stack[-1]
            if next>=curr:  # collide hogha fleet bneghi
                continue # curr ko append nhi krna 
            else:
                stack.append(curr)
      
        return len(stack) 
        