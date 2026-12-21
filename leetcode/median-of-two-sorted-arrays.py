class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        half = (len(nums1) + len(nums2) + 1) // 2
        left, right = 0, len(nums1)

        while left <= right:
            cut_1 = (left + right) // 2
            cut_2 = half - cut_1

            l1 = nums1[cut_1 - 1] if cut_1 > 0 else float("-inf")
            r1 = nums1[cut_1] if cut_1 < len(nums1) else float("inf")
            l2 = nums2[cut_2 - 1] if cut_2 > 0 else float("-inf")
            r2 = nums2[cut_2] if cut_2 < len(nums2) else float("inf")

            if l1 > r2:
                right = cut_1 - 1
            elif l2 > r1:
                left = cut_1 + 1
            else:
                if (len(nums1) + len(nums2)) % 2 == 1:
                    return max(l1, l2)
                return (max(l1, l2) + min(r1, r2)) / 2.0