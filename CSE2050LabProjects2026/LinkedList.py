# Your Name: Alondra Martinez
# Gradescope HW Assignment 1 

class LLNode:
    def __init__(self, data, link=None):
        """A linked list node"""
        self.data = data
        self.link = link
        
    def __len__(self):
        """Reursively calculates how many items are in LL starting at this node"""
        if self.link is None: return 1
        return 1 + len(self.link)
    
    def __repr__(self):
        """Recursively prints all nodes"""
        return ''.join(self._repr([]))
   
    def _repr(self, item_list):
        """Helper function (so item_list can be initialized as an empty mutable)"""
        if self.link is None: item_list.append(f"{self.data}")
        else:
            item_list.append(f"{self.data} ->")
            self.link._repr(item_list)
        return item_list
    
    def get_tail(self):
        """Recursively gets the item stored in the tail node"""
        if self.link is None:
            return self.data
        else:
            return self.link.get_tail()

    def add_last(self, item):
        """Recursively walks to the tail node, then adds a new node after it"""
        if self.link is None:
            self.link = LLNode(item)
        else:
            self.link.add_last(item)

    def sum_all(self):
        """Recursively adds up all items in the linked list and returns the total"""
        if self.link is None:
            return self.data
        else:
            return self.data + self.link.sum_all()
    
    def reverse(self, prev=None):
        """Recursively reverses the linked list in place, returns the new head"""
        if self.link is None:
            self.link = prev
            return self
        else:
            old_next = self.link
            self.link = prev
            return old_next.reverse(self)


class LinkedList:
    def __init__(self, items=None):
        """Initializes a new empty LinkedList"""
        self._head = None
        if items is not None:
            for item in items:
                self.add_last(item)

    def add_first(self, item):
        """Adds to beginning of Linked List"""
        self._head = LLNode(item, self._head)

    def remove_first(self):
        """Removes and returns first item"""
        if self._head is None: raise RuntimeError('Cannot remove from an empty list.')
        item = self._head.data
        self._head = self._head.link
        return item
  
    def __repr__(self):
        """Recursively prints the Linked List"""
        return repr(self._head)
    
    def __len__(self):
        """Returns the number of nodes in Linked List"""
        return len(self._head) if self._head else 0

    def add_last(self, item):
        """Adds item to end of Linked List"""
        if self._head is None: return self.add_first(item)
        self._head.add_last(item)

    def sum_all(self):
        """Returns sum of all items in Linked List"""
        return self._head.sum_all() if self._head else 0

    def reverse(self):
        """Reverses linked list"""
        self._head = self._head.reverse() if self._head else None

    def get_tail(self):
        """Returns the item stored in tail"""
        return self._head.get_tail() if self._head else None