# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        arr = []

        curr1 = list1
        while curr1:
            arr.append(curr1.val)
            curr1 = curr1.next

        curr2 = list2
        while curr2:
            arr.append(curr2.val)
            curr2 = curr2.next

        arr.sort()

        dummy = ListNode()
        curr3 = dummy

        for num in arr:
            curr3.next = ListNode(num)
            curr3 = curr3.next

        head = dummy.next

        return head



        