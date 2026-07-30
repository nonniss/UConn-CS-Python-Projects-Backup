#Alondra Martinez
#Collaborators: Isabella Thomas
#Lab 8

class Entry:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __str__(self):
        return str(self.key) + " : " + str(self.value)

class ListMapping:
    def __init__(self):
        self._entries = []

    def put(self, key, value):
        """ Add key-value entry. """
        # if the key already exists just update the value
        e = self._entry(key)
        if e is not None:
            e.value = value
        else:
            # key wasnt there so add a new entry
            self._entries.append(Entry(key, value))

    def get(self, key):
        """ Returns the value associated with key. """
        e = self._entry(key)
        if e is not None:
            return e.value
        else:
            raise KeyError

    def remove(self, key):
        """ Remove the object associated with key. """
        # go through and find the one we want to remove
        for e in self._entries:
            if e.key == key:
                self._entries.remove(e)
                return
        # if we never found it
        raise KeyError

    def _entry(self, key):
        """ Scan through all entries in the list. """
        for e in self._entries:
            if e.key == key:
                return e
        return None

    def __len__(self):
        """ Returns total number of entries added in the list. """
        return len(self._entries)

    def __contains__(self, key):
        """ Returns True if key exist, else returns False. """
        if self._entry(key) is None:
            return False
        else:
            return True

    def items(self):
        """ Returns an iterator over the key-value pairs as tuples. """
        return ((e.key, e.value) for e in self._entries)


if __name__ == "__main__":
    map = ListMapping()
    map.put(1, "one")
    map.put(2, "two")
    map.put(3, "three")
    map.put(4, "four")
    print(map.get(1))
    print(map.get(3))
    print(map.get(4))