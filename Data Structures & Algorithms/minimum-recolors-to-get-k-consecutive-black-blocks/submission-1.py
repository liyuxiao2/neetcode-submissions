class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        num_recolor = 0
        min_recolor = float("inf")
        l, r = 0, 0

        while r < len(blocks):
            if blocks[r] == "W":
                num_recolor += 1
                
            if (r - l + 1) > k:
                if blocks[l] == "W":
                    num_recolor -= 1
                l += 1

            if (r - l + 1) == k:
                print(l,r, num_recolor)
                min_recolor = min(num_recolor, min_recolor)
            
            r += 1

        return min_recolor


            

