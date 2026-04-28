class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        #dsaldkashrla
           
    def top(self):
        if not self.is_empty():
            return self.items[-1]
      
    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        print(self.items)

#create a stack
s = Stack()

#push elements to stack
s.push(1)#add 1 to stack
s.push(2)#add 2 to stack
s.push(3)#add 3 to stack

#display stack
s.display()#push from stack

print(s.pop())#pop from stack
s.display()

print(s.top())#top from stack
s.display()

print(s.is_empty())#isEmpty from stack
