class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        
        # Correctly iterate through indices and values using enumerate
        for i, a in enumerate(nums):
            # Calculate the required complement value
            complement = target - a
            
            # Check if the complement has already been seen
            if complement in seen:
                # Return the index of the complement and the current index
                return [seen[complement], i]
            
            # Store the current value and its index in the dictionary
            seen[a] = i

if __name__ == "__main__":
    # 1. Create an instance of your Solution class
    solver = Solution()
    
    # 2. Define a list of test numbers
    test_cases = [121, -121, 10, 12321]
    
    print(solver.twoSum(test_cases, 0)) 
