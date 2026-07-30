# A class that stores key value pairs
# Map ADT supports at a minimu
#     * put(key, value) - adds a key:value pair 
#     * get(key) - returns the value associated with the key

class Entry:
    def __init__(self, key, value):
        self.key = key
        self.value = value

# Mapping class
# Implements the Mapping ADT: Stores the key-value pairs in a list
   #Initialize an empty list to store the data
#Implements the assignment m[key] = value

class Mapping:
    def __init__(self):
        self._L = [] # list to hold our items

    def __setitem__(self, key, value):
        bucket = self.hash(key)
        #Case 1: key in dict
        for entry in self._L[bucket]:
            if entry.key == key:
                entry.value = value
                return 
        
        #Case 2: key not already in mapping
        self._L.append(Entry(key, value))