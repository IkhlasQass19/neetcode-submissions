# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseString(self, s):
        return s[::-1]

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        element1 = l1
        element2 = l2

        s1, s2 = "", ""

        while element1:
            s1 += str(element1.val)
            element1 = element1.next

        while element2:
            s2 += str(element2.val)
            element2 = element2.next

        revers1 = self.reverseString(s1)
        revers2 = self.reverseString(s2)

        sumElement = int(revers1) + int(revers2)
        charSumElement = str(sumElement)

        dummy = ListNode(0)
        l3 = dummy

        for i in range(len(charSumElement) - 1, -1, -1):
            l3.next = ListNode(int(charSumElement[i]))
            l3 = l3.next

        return dummy.next