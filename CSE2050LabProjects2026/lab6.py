# Your Name: Alondra Martinez
# Your Collaborator Name: Isabella Thomas (lab partner)
# forgot to add names to the file before, but we are both working on this lab together. will submit the file with both of our names now on gradescope.

class OrderedList:
    def __init__(self, items=None):
        """Initialize an ordered list. If `items` is specified, the OrderedList starts with the items in that collection"""
        self._L = sorted(list(items)) if items is not None else list()
            
    def add(self, item):
        """adds item to the list"""
        self._L.append(item)
        self._L.sort()

    def remove(self, item):
        """removes the first occurrence of item from the list. Raise a RuntimeError if the item is not present."""
        if not item in self: raise RuntimeError(f"{item} not in OrderedList")
        self._L.remove(item)

    def __getitem__(self, index):
        """returns the item with the given index in the sorted list."""
        return self._L[index]

    def __iter__(self):
        """returns an iterator over the ordered list that yields the items in sorted order."""
        return iter(self._L)

    def __len__(self):
        """returns the length of the ordered list."""
        return len(self._L)

    def __contains__(self, item):
        """returns true if there is an item of the list equal to item."""
        return self._bs(item, 0, len(self))

    def _contains_list(self, item):
        return item in self._L

    def _contains_bs_slow(self, item):
        return self.__contains_bs_slow(self._L[:], item)
    
    def __contains_bs_slow(self, L, item):
        if len(L) == 0: return False            
        median = len(L) // 2
        if item == L[median]: return True
        elif item < L[median]: return self.__contains_bs_slow(L[:median], item)
        else: return self.__contains_bs_slow(L[median + 1:], item)

    def _binary_search_boundary(self, val, include_equal=True):
        left, right = 0, len(self)
        while left < right:
            mid = (left + right) // 2
            if self._L[mid] < val or (not include_equal and self._L[mid] == val):
                left = mid + 1
            else:
                right = mid
        return left

    # TODO: Implement O(logn) binary search 
    def _bs(self, item, left, right):
        """searches for item using left and right indices instead of slicing"""
        # base case - item not in list (search space is empty)
        if left >= right:
            return False

        mid = (left + right) // 2

        # base case: found the item
        if self._L[mid] == item:
            return True

        # item would be in the left half
        elif item < self._L[mid]:
            return self._bs(item, left, mid)

        # item would be in the right half
        else:
            return self._bs(item, mid + 1, right)

    # TODO: Implement O(logn+k) range_query
    def range_query(self, start_val, end_val):
        """Returns all elements x where start_val <= x <= end_val"""

        # edge case: empty list or invalid range
        if len(self) == 0 or start_val > end_val:
            return []

        # find index of first element >= start_val
        left_index = self._binary_search_boundary(start_val, include_equal=True)

        # find index of first element > end_val
        right_index = self._binary_search_boundary(end_val, include_equal=False)

        # return the slice between those two boundaries
        return self._L[left_index:right_index]