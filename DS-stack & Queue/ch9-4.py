class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
    
    def is_empty(self):
        return len(self.items) == 0
    
    def front(self):
        if not self.is_empty():
            return self.items[0]  

    def display(self):
        print(self.items)  

#create a queue
q = Queue()

#enqueue elements to queue
q.enqueue(1)#add 1 to queue
q.enqueue(2)#add 2 to queue
q.enqueue(3)#add 3 to queue 

#display queue
q.display()

#dequeue element from queue
print(q.dequeue())#pop from stack
q.display()

#front element of queue
print(q.front())#top from stack

#is queue empty?
print(q.is_empty())#isEmpty from stack
  