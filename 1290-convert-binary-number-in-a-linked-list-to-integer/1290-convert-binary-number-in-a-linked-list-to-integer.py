# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        x=''
        curr=head
        while curr:
            x+=str(curr.val)
            curr=curr.next
        return int(x,2)

        