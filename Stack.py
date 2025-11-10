class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[-1]
    def size(self):
        return len(self.items)
    def __str__(self):
        return str(self.items)
    def reverse_string(my_string):
        reversed_string = ""
        s = Stack()
        for letter in my_string:
            s.push(letter)
        while(not s.is_empty()):
            reversed_string += s.pop()
        return str(reversed_string)
            
if __name__ == "__main__":
    s = Stack()
    print(s)            # Print Empty Stack, Nothing Pushed
    print(s.is_empty()) # Returns True, Nothing Pushed
    s.push(1)           # Add the integer 1 to the Stack
    print(s)            # Displays the Stack as [1]
    s.push(2)
    s.push(3)
    print(s)            # Displays the whole stack
    print(s.pop())      # Displays last added integer, Removes the last added integer
    print(s)            # Displays the list with the last integer removed
    print(s.peek())     # Displays the last added integer, No Removal
    print(s)
    print(s.size())     # Displays the size of the Stack using an integer
    