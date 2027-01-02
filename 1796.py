class Solution:
    def secondHighest(self, s: str) -> int:
        largest , second = -1,-1
        for i in s:
            if i.isdigit():
                num = int(i)
                if num > largest:
                    second = largest
                    largest = num
                elif second < num < largest:
                    second = num
                 
        return second
