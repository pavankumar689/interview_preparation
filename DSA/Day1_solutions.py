# leetcode question number: 1
# title: Two Sum

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i in range(len(nums)):
            if target-nums[i] in dic:
                return [i,dic[target-nums[i]]]
            dic[nums[i]]=i
        return []
    
# Time complexity: O(n)
# Space complexity: O(n)
# Explanation: We use a dictionary to store the numbers we have seen so far and their indices. For each number, we check if the complement (target - current number) exists in the dictionary. If it does, we return the indices. If not, we add the current number and its index to the dictionary. This allows us to find the solution in a single pass through the list.

# leetcode question number: 217
# title: Contains Duplicate

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        elements=set()
        for i,num in enumerate(nums):
            if num in elements:
                return True
            elements.add(num)
        return False
        
# Time complexity: O(n)
# Space complexity: O(n)
# Explanation: We use a set to keep track of the elements we have seen so far. As we iterate through the list, we check if the current number is already in the set. If it is, we return True, indicating that there is a duplicate. If not, we add the number to the set. If we finish iterating through the list without finding any duplicates, we return False.

# leetcode question number: 121
# title: Best Time to Buy and Sell Stock

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        minprice=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<minprice:
                minprice=prices[i]
            maxprofit=max(maxprofit,prices[i]-minprice)
        return maxprofit

# Time complexity: O(n)
# Space complexity: O(1)
# Explanation: We keep track of the minimum price we have seen so far and the maximum profit we can achieve. As we iterate through the list of prices, we update the minimum price if we find a lower price. We also calculate the potential profit for each price by subtracting the minimum price from the current price and update the maximum profit if this potential profit is higher than the current maximum profit.
