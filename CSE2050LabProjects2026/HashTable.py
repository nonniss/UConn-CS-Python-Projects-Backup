#Alondra Martinez
#Collaborators: Isabella Thomas
#Lab 8

from ListMapping import ListMapping

class HashTable:
    def __init__(self):
        self._htsize = 5      # initial size of hash table
        self._buckets_array = [ListMapping() for i in range(self._htsize)]
        self._n = 0           # number of items added in map

    def put(self, key, value):
        """ put the key-value pair in the right bucket. """
        # find the right bucket first
        bucket = self._get_bucket(key)

        # if the key isnt already in there, we're adding something new
        if key not in bucket:
            self._n += 1

        bucket.put(key, value)

        # double if we hit the size limit
        if self._n >= self._htsize:
            self._double()

    def get(self, key):
        """ Returns the value associated with key from the right bucket. """
        bucket = self._get_bucket(key)
        return bucket.get(key)

    def _get_bucket(self, key):
        """ Returns the right jth bucket depending on key. """
        # hash the key and mod by size to get the index
        j = hash(key) % self._htsize
        return self._buckets_array[j]

    def remove(self, key):
        """ Remove the object associated with key. """
        bucket = self._get_bucket(key)
        bucket.remove(key)
        # decrease count after removing
        self._n -= 1

    def _double(self):
        """ Doubles the size of hash table. """
        # save the old buckets so we can copy everything over
        old_buckets = self._buckets_array

        # double the size and make new empty buckets
        self._htsize *= 2
        self._buckets_array = [ListMapping() for i in range(self._htsize)]

        # reset count and re-add everything into the new buckets
        self._n = 0
        for bucket in old_buckets:
            for key, value in bucket.items():
                self.put(key, value)


if __name__ == "__main__":
    HM = HashTable()

    HM.put(1, "one")
    HM.put(2, "two")
    HM.put(3, "three")
    HM.put(4, "four")
    HM.put(5, "five")
    HM.put(6, "six")
    HM.put("ten", 10)

    assert(HM.get(2) == "two")
    assert(HM.get(4) == "four")
    assert(HM.get("ten") == 10)
    assert(HM._htsize == 10)
    assert(HM._n == 7)
    print("PASSED")