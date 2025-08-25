from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ext_lst1 = self.extract_linked_list_to_list(list1)
        ext_lst2 = self.extract_linked_list_to_list(list2)

        merge_list = ext_lst1 + ext_lst2
        sort_list = sorted(merge_list)

        if not sort_list:
            return None

        head = ListNode(sort_list[0])
        current = head

        for val in sort_list[1:]:
            current.next = ListNode(val)
            current = current.next

        return head

    def extract_linked_list_to_list(self, list: Optional[ListNode]) -> list:
        if not list:
            return []

        result = []

        current = list
        while current:
            result.append(current.val)
            current = current.next

        return result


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

list1 = create_linked_list([1, 2, 4])
list2 = create_linked_list([1, 3, 4])
print("List1:", print_linked_list(list1))
print("List2:", print_linked_list(list2))

result = solution.mergeTwoLists(list1, list2)

print(print_linked_list(result))
