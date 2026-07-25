# Two sum
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i


if __name__ == "__main__":
    solution = Solution()  

    nums = [2, 7, 11, 15]
    target = 9
    print(solution.twoSum(nums, target))  # [0, 1]

    nums = [3, 2, 4]
    target = 6
    print(solution.twoSum(nums, target))  # [1, 2]

    nums = [3, 3]
    target = 6
    print(solution.twoSum(nums, target))  # [0, 1]

