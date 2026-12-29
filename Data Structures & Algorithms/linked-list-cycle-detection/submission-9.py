# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        if not slow:
            return False
        fast = head.next

        while not slow is fast and fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return not (fast is None or fast.next is None)