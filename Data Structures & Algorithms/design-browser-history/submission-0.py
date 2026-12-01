class LinkedNode: 
    def __init__(self, val): 
        self.prev = None
        self.next = None
        self.val = val

class BrowserHistory:

    def __init__(self, homepage: str):
        self.totalPages = 0
        self.head = LinkedNode(homepage)
        self.tail = LinkedNode('')
        self.current = self.head
        self.currentSteps = 0
        self.currentPage = 0

    def visit(self, url: str) -> None:
        node = LinkedNode(url)
        node.prev = self.current
        node.next = self.tail

        self.current.next = node
        self.tail.prev = node
        self.current = node

        self.totalPages = self.totalPages - self.currentSteps + 1
        self.currentSteps = 0
        self.currentPage += 1

    def back(self, steps: int) -> str:
        cur = self.current 

        for _ in range(steps):
            if not cur.prev: 
                break
            cur = cur.prev 
            self.currentSteps += 1
            self.currentPage -= 1
        
        self.current = cur
        return cur.val

    def forward(self, steps: int) -> str:
        cur = self.current

        for _ in range(steps):
            if self.currentPage == self.totalPages:
                break
            cur = cur.next
            self.currentSteps -= 1
            self.currentPage += 1
        
        self.current = cur 
        return cur.val 

    
# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)