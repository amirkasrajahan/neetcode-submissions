class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        head, tail = 0, len(numbers) - 1
        while head < tail:
            curr = numbers[head] + numbers[tail]
            if curr == target:
                return [head + 1, tail + 1]
            if curr < target:
                head += 1
            else:
                tail -= 1
            

            