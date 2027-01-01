class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dict1={}
        for i in nums:
            if i not in dict1:
                dict1[i]=1
            else:
                dict1[i]+=1

        ans=[]
        constraint=len(nums)//3
        for key,value in dict1.items():
            if value>constraint:
                ans.append(key)
        return ans