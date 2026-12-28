# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head 

        while fast != None and fast.next != None:
            slow = slow.next # move 1 node forward
            fast = fast.next.next # move 2 node forward

            if slow == fast:
                return True


        return False