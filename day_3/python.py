class Solution:
    def romanToInt(self, s: str) -> int:
        sum = 0

        for i in s[::-1]:
            if i == 'I':
                if sum < 5:
                    sum += 1
                else:
                    sum -= 1

            elif i == 'V':
                sum += 5

            elif i == 'X':
                if sum < 50:
                    sum +=10
                else:
                    sum -=10

            elif i == 'L':
                sum += 50
            
            elif i == 'C':
                if sum < 500:
                    sum += 100
                else:
                    sum -= 100
            
            elif i == 'D':
                sum += 500
            
            elif i == 'M':
                sum += 1000

        print(sum)

sol = Solution()

print(sol.romanToInt("MMMDCCCLIV"))
