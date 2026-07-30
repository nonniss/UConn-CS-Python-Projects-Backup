# Name: Alondra Martinez
# Lab partner: Isabella Thomas

# This file empty on purpose - add the correct classes/methods below

class Entry:
    def __init__(self, item, priority):
        # store the item and its priority
        self.item = item
        self.priority = priority

    def __lt__(self, other):
        # lower priority number means higher importance
        return self.priority < other.priority

    def __eq__(self, other):
        # equal if both item and priority are the same
        return self.item == other.item and self.priority == other.priority


class PQ_UL:
    # priority queue using an UNORDERED list
    # insert is fast, but find_min and remove_min are slow (i have to search everything)

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def insert(self, item, priority):
        # throw it in, we dont really care about the order here
        self._data.append(Entry(item, priority))

    def find_min(self):
        # have to scan the whole list to find the smallest priority
        min_entry = self._data[0]
        for e in self._data:
            if e < min_entry:
                min_entry = e
        return min_entry

    def remove_min(self):
        # find the min first then remove it
        min_entry = self.find_min()
        self._data.remove(min_entry)
        return min_entry


class PQ_OL:
    # priority queue using an ORDERED (sorted) list
    # insert is slower because we have to re-sort, but find_min and remove_min are fast

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def insert(self, item, priority):
        # add it then sort so smallest priority is always at the front
        self._data.append(Entry(item, priority))
        self._data.sort()

    def find_min(self):
        # since its sorted the first one is always the min
        return self._data[0]

    def remove_min(self):
        # pop from the front since thats where the min is
        return self._data.pop(0)