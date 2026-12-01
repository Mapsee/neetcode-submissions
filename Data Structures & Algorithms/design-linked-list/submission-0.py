class LinkedNode:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = LinkedNode(0)
        self.tail = LinkedNode(0)
        self.head.next = self.tail 
        self.tail.prev = self.head 
        self.length = 0

    def get(self, index: int) -> int:
        if index >= self.length: 
            return -1 
        
        cur = self.head.next
        for i in range(index):
            cur = cur.next

        return cur.val 


    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)
        

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.length, val)
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.length: 
            return 

        node = LinkedNode(val)
        
        cur = self.head
        for i in range(index):
            cur = cur.next 
        
        node.prev = cur
        node.next = cur.next
        cur.next.prev = node
        cur.next = node

        self.length += 1

        

    def deleteAtIndex(self, index: int) -> None:
        if index >= self.length: 
            return 
        
        cur = self.head

        for i in range(index):
            cur = cur.next
        
        cur.next = cur.next.next
        cur.next.prev = cur

        self.length -= 1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)