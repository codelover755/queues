"""
Basic Operations
1. Enqueue - adding an element to the end of a queue
2. Dequeue - removing an element from the front queue
3. IsEmpty - Check if queue is empty or not
4. Full - Check if the queue is full
5. Peek - Shows the value of the front of the queue
6. Display - SHows the number of items in the queue
"""

class Queue:
    def __init__(self,n):
        self.list = []
        self.length = n
    def display(self):
        print(self.list)
    def enqueue(self,item):
        if len(self.list) < self.length:
            self.list.append(item)
        else:
            print("Queue Full")
    def isempty(self):
        if len(self.list) == 0:
            print("Empty")
        else:
            print("Not Empty")
    def dequeue(self):
        if len(self.list) == 0:
            print("Queue is already empty")
        else:
            self.list.pop(0)
    def isfull(self):
        if len(self.list) == self.length:
            self.display()
            print("Queue is full")
        else:
            print("Not Full")
    def peek(self):
        if len(self.list) > 0:
            print(self.list[0])
        else:
            print("No items in Queue")
            
queue1 = Queue(4)
queue1.isempty()
queue1.enqueue(2)
queue1.isempty()
queue1.enqueue(3)
queue1.enqueue(4)
queue1.enqueue(4)
queue1.isfull()
queue1.dequeue()
queue1.display()
queue1.peek()

