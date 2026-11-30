# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head
        if not fast.next.next:
            return fast.val + fast.next.val
        while fast and fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None

        prev = None
        curr = second
        while curr:
            after = curr.next
            curr.next = prev
            prev = curr
            curr = after

        second = prev
        first = head

        res = 0
        while first:
            res = max(res,first.val + second.val)
            first = first.next
            second = second.next
        
        return res

        