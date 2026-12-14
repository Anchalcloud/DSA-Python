'''## LeetCode 43 – Multiply Strings

**Difficulty:** Medium  
**Topics:** Strings, Math, Simulation

### Approach: Grade-School Multiplication

Solved the problem by simulating multiplication digit by digit without converting the complete input strings into integers.

- Created a result array of size `len(num1) + len(num2)` to store individual digits.
- Used nested loops to multiply each digit of `num1` with each digit of `num2`.
- Added the existing result digit and carry to each multiplication.
- Stored the ones digit using `% 10`.
- Calculated the carry using `// 10`.
- Converted the final digit array into a string and removed leading zeros.
- Handled multiplication by zero separately.

### Complexity Analysis

- **Time Complexity:** \(O(m \times n)\), where `m` and `n` are the lengths of the input strings.
- **Space Complexity:** \(O(m+n)\) for the result array.

### Key Learnings

- Simulating multiplication manually.
- Understanding digit positions and carry propagation.
- Using arrays to store large-number results.
- Avoiding integer conversion for very large numbers.

**Status:** Accepted on LeetCode.'''

#solution
class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        if num1 == "0" or num2 == "0":
            return "0"

        result = [0] * (len(num1) + len(num2))
        i=len(num1)-1
        while i >= 0:
            j=len(num2)-1
            carry=0
            current =0 
            start=1
            while j >= 0:
                product = (
                    int(num1[i]) * int(num2[j])
                    + result[i + j + 1]
                    + carry
                )

                result[i + j + 1] = product % 10
                carry= product // 10
                
                j-=1
                
            result[i] += carry
            i -= 1

        return ''.join(map(str, result)).lstrip('0')


            


               

