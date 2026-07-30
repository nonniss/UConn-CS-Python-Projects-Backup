# Alondra Martinez
# Homework 4 
# Emergency Room Simulation

import random

# April 23 - starting this now, gonna try to understand the heap stuff first

class Patient:
    def __init__(self, name, severity):
        self.name = name
        self.severity = severity

    def __lt__(self, other):
        # higher severity = higher priority so we flip the sign
        return self.severity > other.severity

class PriorityQueue:
    def __init__(self):
        self._entries = []

    def is_empty(self):
        return len(self._entries) == 0

    def push(self, item):
        self._entries.append(item)
        self._upheap(len(self._entries) - 1)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from an empty priority queue")
        self._swap(0, -1)
        item = self._entries.pop()
        self._downheap(0)
        return item

    def _parent(self, i):
        return (i - 1) // 2

    def _children(self, i):
        left = 2 * i + 1
        right = 2 * i + 2
        return range(left, min(len(self._entries), right + 1))

    def _swap(self, a, b):
        L = self._entries
        L[a], L[b] = L[b], L[a]

    def _upheap(self, i):
        # swap with parent until we're in the right spot
        parent = self._parent(i)
        if i > 0 and self._entries[i] < self._entries[parent]:
            self._swap(i, parent)
            self._upheap(parent)

    def _downheap(self, i):
        # april 24 - this part gave me trouble, kept getting wrong order
        children = self._children(i)
        if children:
            best = min(children, key=lambda c: self._entries[c])
            if self._entries[best] < self._entries[i]:
                self._swap(i, best)
                self._downheap(best)

class EmergencyRoom:
    def __init__(self):
        self.waiting_room = PriorityQueue()
        self.treated_patients = []

    def admit_patient(self, patient):
        self.waiting_room.push(patient)
        print(f"{patient.name} admitted to the emergency room with severity {patient.severity}")

    def treat_patient(self):
        if not self.waiting_room.is_empty():
            patient = self.waiting_room.pop()
            self.treated_patients.append(patient)
            print(f"Treating {patient.name} with severity {patient.severity}")

    def simulate_emergency_room(self, num_patients):
        for i in range(num_patients):
            name = f"Patient-{i+1}"
            severity = random.randint(1, 10)
            patient = Patient(name, severity)
            self.admit_patient(patient)

        while not self.waiting_room.is_empty():
            self.treat_patient()

if __name__ == "__main__":
    random.seed(42)
    er = EmergencyRoom()
    er.simulate_emergency_room(10)