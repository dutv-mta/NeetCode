from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()

        if not head:
            return False

        current = head
        while current:
            if current in seen:
                return True
            seen.add(current)
            current = current.next
        return False


    def create_linked_list(self, arr, index: int) -> Optional[ListNode]:
        if not arr:
            return None

        nodes = [ListNode(val) for val in arr]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i+1]

        if index != -1:
            nodes[-1].next = nodes[index]

        return nodes[0]


solution = Solution()
arr = [1, 2, 3, 4, 5, 1]
head = solution.create_linked_list(arr, 1)
print(solution.hasCycle(head))