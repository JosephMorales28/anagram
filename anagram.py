from collections import Counter

class Solution:
   def isAnagram(self,s:str,t:str)->bool:
      counter_s=Counter(s)
      counter_t=Counter(t)
      return counter_s == counter_t

sol=Solution()

result=sol.isAnagram('listen','silent')
result2=sol.isAnagram('listen','Joseph')
print(result)###return true###
print(result2)###return false###
