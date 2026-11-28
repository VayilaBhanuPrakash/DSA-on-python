# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        

        return self.mergeSort(lists,0,len(lists) - 1)
    def mergeSort(self,arr,l,r):
        if l == r:
            return arr[l]
        mid = l + (r - l) // 2
        left = self.mergeSort(arr,l,mid)
        right = self.mergeSort(arr,mid + 1, r)
        return self.merge(left,right)
    
    def merge(self,left,right):
        dummy = ListNode(0)
        curr = dummy

        while left and right:
            if left.val < right.val:
                curr.next = left
                left = left.next
                curr = curr.next
            else:
                curr.next = right
                right = right.next
                curr = curr.next
        if left:
            curr.next = left
        if right:
            curr.next = right
        
        return dummy.next

        
        