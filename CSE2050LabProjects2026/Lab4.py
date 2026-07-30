# Lab 4 - Linked Lists CSE 2050 Gradescope / Module 4, Alondra Martinez
# This class is provided for you - you do not need to change anything
class Node:
    '''Node class for linked data structures

        Example:
        --------
            2 Node objects with 1-directional linking
                _____________      _____________
                | class: Node |    | class: Node |
                |-------------|    |-------------|
                | item = 3    |    | item = 4    |
                | _next = ----|--->| _next = ----|---> None
                |_____________|    |_____________|   
    '''

    def __init__(self, item, _next = None):
        'initialize with data and location of next node'
        self.item = item
        self._next = _next

    def __iter__(self):
        yield self.item 
        if self._next is not None: yield from self._next

    def __repr__(self):
        return f"Node({self.item})"

class LinkedList:
    '''LinkedList supporing O(1) add_first, remove_first, add_last'''

    def __init__(self, items=None):
        'initialize a new LinkedList w/ optional collection items'
        # set up an empty list first
        self._head = None
        self._tail = None
        self._len = 0

        # if the user passed in items, add them one by one
        if items is not None:
            for item in items:
                self.add_last(item)  # add_last keeps order the same

    def add_first(self, item):
        'adds item to beginning of linked list'

        # create a new node that points to the current head
        new_node = Node(item, self._head)

        # update head to our new node
        self._head = new_node

        # if list was empty, tail also needs to point to new node
        if self._tail is None:
            self._tail = new_node

        # update len
        self._len += 1

    def add_last(self, item):
        'adds item to end of linked list'

        # if list is empty, just use add_first
        if self._head is None:
            self.add_first(item)
            return

        # create a new node and hook it onto the end
        new_node = Node(item)
        self._tail._next = new_node

        # update tail to our new node
        self._tail = new_node

        # update len
        self._len += 1

    def remove_first(self):
        'removes item from beginning of linked list'

        # cant remove from empty list
        if self._len == 0:
            raise RuntimeError("can't remove from an empty list")

        # if this is the last node, tail becomes None too
        if self._head == self._tail:
            self._tail = None

        # save the item so we can return it
        item = self._head.item

        # move head forward one node
        self._head = self._head._next

        # update len
        self._len -= 1

        return item

    def find_middle(self):
        '''
        Find and return the middle element of a linked list in O(n) time
        
        Uses two pointers where one pointer moves twice as fast as the other.
        When the fast pointer reaches the end, the slow pointer will be at the middle.
        
        For lists with even number of elements, returns the second middle element
        e.g., for [1->2->3->4], returns 3
        
        Returns:
        --------
        The middle element's value, or None if the list is empty
        '''

        # empty list case
        if self._head is None:
            return None

        # slow moves 1 step, fast moves 2 steps (tortoise and hare)
        slow = self._head
        fast = self._head

        while fast is not None and fast._next is not None:
            slow = slow._next
            fast = fast._next._next

        return slow.item

    def __len__(self):
        'returns number of nodes in Linked list'
        return self._len

    def __iter__(self):
        'Allows iteration in a for loop'
        if self._head is not None: yield from self._head

    def __repr__(self):
        str_head = f"Head: {self._head}"
        str_tail = f"Tail: {self._tail}"

        L_nodes = []
        for node in self:
            L_nodes.append(repr(node)+ '-->')

        return f"LinkedList:\n\t{str_head}\n\t{str_tail}\n\t{''.join(L_nodes)}{None}"