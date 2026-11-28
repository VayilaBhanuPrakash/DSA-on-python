# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, head1: Optional[ListNode], head2: Optional[ListNode]) -> Optional[ListNode]:
        if not head1 and not head2:
            return Node(0)
        
        prev = None
        curr = head1
        while curr:
            after = curr.next
            curr.next = prev
            prev = curr
            curr = after
        head1 = prev
        prev = None
        curr = head2
        while curr:
            after = curr.next
            curr.next = prev
            prev = curr
            curr = after
        head2 = prev
        
        carry = 0
        res = ListNode(0)
        curr = res  

        while head1 or head2 or carry:
            summ = (head1.val if head1 else 0) + (head2.val if head2 else 0) + carry
            if summ > 9:
                vall = summ - 10
                carry = 1
            else:
                vall = summ
                carry = 0
            curr.next = ListNode(vall)
            curr = curr.next
            head1 = head1.next if head1 else None
            head2 = head2.next if head2 else None
            
        prev = None
        curr = res.next
        while curr:
            after = curr.next
            curr.next = prev
            prev = curr
            curr = after
        head2 = prev
        return prev




        