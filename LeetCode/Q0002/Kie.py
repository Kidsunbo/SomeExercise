class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        length1, length2 = 0, 0
        head1, head2 = l1, l2
        while head1:
            length1 += 1
            head1 = head1.next
        while head2:
            length2 += 1
            head2 = head2.next
        if length1 > length2:
            head1, head2 = l1, l2
        else:
            head1, head2 = l2, l1
        result1 = head1
        carry = 0
        while head1:
            value = head1.val + carry
            if head2:
                value += head2.val
                head2 = head2.next
            carry = value // 10
            head1.val = value % 10
            if not head2 and carry == 0:
                break
            if not head1.next:
                head1.next = ListNode()
            head1 = head1.next
        return result1
            
        


def build(values: list[int]) -> ListNode | None:
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(node: ListNode | None) -> list[int]:
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    print(to_list(s.addTwoNumbers(build([9,9,9,9,9,9]), build([9,9,9]))))
