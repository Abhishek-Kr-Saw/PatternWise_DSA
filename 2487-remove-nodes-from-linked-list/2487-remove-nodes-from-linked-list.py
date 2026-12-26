# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        nxt = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = prev

            prev = curr
            curr = nxt

        return prev

        # step1: preserve the next
        # step2: change the pointer
        # step3: move prev and curr

    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        head = self.reverseList(head)

        curr = head
        maxi = float('-inf')

        dummy = ListNode()
        ll = dummy   
        while curr:
            if curr.val >= maxi: 
                ll.next = curr
                ll = curr
            maxi = max(maxi, curr.val)
            curr = curr.next
            
        ll.next = None
        return self.reverseList(head)