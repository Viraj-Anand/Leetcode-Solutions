class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        # the projections on both axes must overlap by a positive length
        return (min(rec1[2], rec2[2]) > max(rec1[0], rec2[0])
                and min(rec1[3], rec2[3]) > max(rec1[1], rec2[1]))
