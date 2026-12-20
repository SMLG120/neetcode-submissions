class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        # Step 1: Sort the array.
        # Sorting allows us to use two pointers and skip duplicates.
        nums.sort()

        # res stores all valid quadruplets.
        # quad stores the current numbers being selected.
        res, quad = [], []

        # Recursive function that finds k numbers
        # whose sum equals target.
        def kSum(k, start, target):

            # Step 2: Recursive case.
            # If k is greater than 2, we select one number
            # and recursively solve the remaining k-1 numbers.
            if k != 2:

                # Iterate through possible starting numbers.
                # len(nums) - k + 1 ensures enough numbers remain.
                for i in range(start, len(nums) - k + 1):

                    # Skip duplicates to avoid generating
                    # the same quadruplet multiple times.
                    if i > start and nums[i] == nums[i - 1]:
                        continue

                    # Choose nums[i] as part of our current combination.
                    quad.append(nums[i])

                    # Recursively find k-1 numbers.
                    # Subtract the chosen number from target.
                    # i + 1 ensures we never reuse an element.
                    kSum(k - 1, i + 1, target - nums[i])

                    # Backtrack:
                    # Remove the previously selected number
                    # so we can explore another possibility.
                    quad.pop()

                return

            # Step 3: Base case.
            # When k == 2, we only need to solve Two Sum.
            # Since the array is sorted, use two pointers.
            l, r = start, len(nums) - 1

            while l < r:

                # Calculate the sum of the two selected numbers.
                current_sum = nums[l] + nums[r]

                # If the sum is too small,
                # move left pointer right to increase the sum.
                if current_sum < target:
                    l += 1

                # If the sum is too large,
                # move right pointer left to decrease the sum.
                elif current_sum > target:
                    r -= 1

                else:
                    # Found a valid pair!
                    # Combine the previous selected numbers
                    # with the two numbers from Two Sum.
                    res.append(quad + [nums[l], nums[r]])

                    # Move left pointer to search for another pair.
                    l += 1

                    # Skip duplicates to avoid repeated pairs.
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        # Step 4: Start with k = 4 because we need four numbers.
        kSum(4, 0, target)

        # Return all unique quadruplets.
        return res