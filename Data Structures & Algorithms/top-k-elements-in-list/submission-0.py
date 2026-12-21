import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        heap = []

        for n in nums:
            freq_dict[n] = freq_dict.get(n,0)+1
        
        for key, val in freq_dict.items():
            heapq.heappush(heap, (val, key))

            if len(heap) > k:
                heapq.heappop(heap)
        result = [item[1] for item in heap]
        return result