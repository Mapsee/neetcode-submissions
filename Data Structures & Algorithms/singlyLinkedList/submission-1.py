class LinkedNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = LinkedNode(0)
        self.size = 0

    
    def get(self, index: int) -> int:
        if index >= self.size:
            return -1
        
        cur = self.head.next
        while index > 0:
            cur = cur.next
            index -= 1
        return cur.val
        

    def insertHead(self, val: int) -> None:
        oldHead = self.head.next
        newHead = LinkedNode(val, oldHead)
        self.head.next = newHead
        self.size += 1
        

    def insertTail(self, val: int) -> None:
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = LinkedNode(val)
        self.size += 1
        

    def remove(self, index: int) -> bool:
        if index >= self.size:
            return False

        cur = self.head

        while index > 0:
            cur = cur.next 
            index -= 1

        cur.next = cur.next.next

        self.size -= 1
        return True

        

    def getValues(self) -> List[int]:
        vals = []

        cur = self.head.next
        while cur:
            vals.append(cur.val)
            cur = cur.next
        
        return vals
        
