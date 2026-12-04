class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        '''
        two ptr ahh trick

        u:
        binary search, how do we represent two arrays as one?
        m:

        p:
        left pointer on smaller number, right pointer on larger
            for median we would cancel these two out
            instead lets binary search from these two points

            how do we calculate mid?
                where does the current left or right sit in respect to all numbers in the array?
                since the way we actually access them is separated
        '''

        A, B = nums1, nums2
        total = len(A) + len(B)
        half = total // 2

        if len(B) < len(A):
            A, B = B, A

        l, r = 0, len(A) - 1

        while True:
            partA = (l + r) // 2
            partB = half - partA - 2

            leftA = A[partA] if partA >= 0 else float('-inf')
            rightA = A[partA + 1] if partA + 1 < len(A) else float('inf')
            leftB = B[partB] if partB >= 0 else float('-inf')
            rightB = B[partB + 1] if partB+1 < len(B) else float('inf')

            if leftA <= rightB and leftB <= rightA:
                if total % 2:
                    return min(rightA, rightB)
                return (max(leftA, leftB) + min(rightA, rightB)) / 2
            elif leftA > rightB:
                r = partA - 1
            else:
                l = partA + 1