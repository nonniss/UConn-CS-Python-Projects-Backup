# Alondra Martinez
# Homework 3 
# User Database

import random
import string

class PasswordError(Exception):
    # custom error for wrong passwords since the starter had it
    def __init__(self, message):
        self.message = message
    def __repr__(self):
        return f"PasswordError: {repr(self.message)}"

class UserRecord:
    def __init__(self, username, password):
        # just store the name [cite: 38, 39]
        self.username = username
        
        # need 8 random chars for the salt [cite: 20, 41]
        # using the string module stuff from the pdf [cite: 26]
        chars = string.ascii_letters + string.digits
        self.salt = "".join(random.choices(chars, k=8))
        
        # don't save plain text passwords [cite: 11]
        # salt it then hash it [cite: 16, 43]
        self.password_hash = hash(self.salt + password)
    
    def __repr__(self):
        return f"UserRecord: {self.username}"

class UserMap:
    def __init__(self):
        # starter values [cite: 73]
        self._num_buckets = 8
        self._max_load_factor = 0.75
        self._len = 0
        # make the initial empty list [cite: 89]
        self._buckets = [None] * self._num_buckets

    def __len__(self):
        # how many people are actually in here [cite: 54]
        return self._len

    def add_user(self, username, password):
        # check if we need to resize before adding [cite: 72]
        if self._len / self._num_buckets >= self._max_load_factor:
            self._double()

        # find where they belong [cite: 63]
        idx = hash(username) % self._num_buckets
        
        # linear probing until we find space [cite: 63]
        while self._buckets[idx] is not None:
            # no duplicate usernames allowed [cite: 64]
            if self._buckets[idx].username == username:
                raise RuntimeError("user already exists!")
            idx = (idx + 1) % self._num_buckets
            
        # finally put them in [cite: 62]
        self._buckets[idx] = UserRecord(username, password)
        self._len += 1

    def __getitem__(self, username):
        # look for the user [cite: 57]
        idx = hash(username) % self._num_buckets
        
        # keep looking while we haven't hit an empty spot
        while self._buckets[idx] is not None:
            if self._buckets[idx].username == username:
                return self._buckets[idx]
            idx = (idx + 1) % self._num_buckets
            
        # if we hit None they aren't here [cite: 58]
        raise KeyError("username not found")

    def __contains__(self, username):
        # reuse getitem logic [cite: 60]
        try:
            self[username]
            return True
        except KeyError:
            return False

    def _double(self):
        # resizing the whole thing [cite: 71]
        old_data = self._buckets
        
        # double buckets and reset len [cite: 71, 74]
        self._num_buckets *= 2
        self._buckets = [None] * self._num_buckets
        self._len = 0
        
        # move every single record to a new spot [cite: 74]
        for item in old_data:
            if item is not None:
                self._rehash_move(item)

    def _rehash_move(self, record):
        # internal helper to move objects during double
        idx = hash(record.username) % self._num_buckets
        while self._buckets[idx] is not None:
            idx = (idx + 1) % self._num_buckets
        self._buckets[idx] = record
        self._len += 1

    def update_password(self, username, current_password, new_password):
        # find them first [cite: 69]
        person = self[username]
        
        # check if they actually know the old password [cite: 31, 33]
        if hash(person.salt + current_password) != person.password_hash:
            raise PasswordError("incorrect password.")  #[cite: 70]
            
        # generate new salt and hash for the new password [cite: 34, 68]
        chars = string.ascii_letters + string.digits
        person.salt = "".join(random.choices(chars, k=8))
        person.password_hash = hash(person.salt + new_password)

    def __repr__(self):
        return "\n".join(f"bucket{b}: {rec}" for b, rec in enumerate(self._buckets))