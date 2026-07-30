class Solution:
    def is_palindrome(self, x):
        if x < 0:
            return False
        num = x
        rev_num = 0
        while num > 0:
            rev_num = rev_num * 10 + num % 10
            num = num // 10
        return rev_num == x

def main():
    solver = Solution();
    test_cases = [121,-121, 1234]

    for i in test_cases:
        result = solver.is_palindrome(i)
        print(f"Is {i} palindrome? {result}")
if __name__ == "__main__":
    main() 
