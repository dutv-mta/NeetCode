from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head

        while current:
            next_temp = current.next
            current.next = prev

            prev = current
            current = next_temp

        return prev


def create_linked_list(arr):
    if not arr:
        return None

    head = ListNode(arr[0])

    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next

    return head


def print_linked_list(head):
    result = []
    current = head
    while current:
        result.append(str(current.val))
        current = current.next
    return " -> ".join(result) if result else "None"


solution = Solution()
arr = [1, 2, 3, 4, 5]
print(print_linked_list(solution.reverseList(create_linked_list(arr))))