# Alondra Martinez
# Homework 4 
# Emergency Room Simulation

import unittest
from hw10 import Patient, PriorityQueue, EmergencyRoom

# April 25 - doing tests last, had to look back at the heap logic a few times

class TestEmergencyRoomSimulation(unittest.TestCase):

    def test_patient_creation(self):
        p = Patient("Nikola Jokic", 7)
        self.assertEqual(p.name, "Nikola Jokic") # my goat
        self.assertEqual(p.severity, 7)

        # higher severity should be "less than" (higher priority)
        p1 = Patient("Jamal Murray", 9)
        p2 = Patient("Aaron Gordon", 3)
        self.assertTrue(p1 < p2)
        self.assertFalse(p2 < p1)

    def test_priority_queue_push_pop(self):
        pq = PriorityQueue()
        self.assertTrue(pq.is_empty())

        pq.push(Patient("A", 5))
        pq.push(Patient("B", 9))
        pq.push(Patient("C", 2))
        self.assertFalse(pq.is_empty())

        # should come out highest severity first
        self.assertEqual(pq.pop().severity, 9)
        self.assertEqual(pq.pop().severity, 5)
        self.assertEqual(pq.pop().severity, 2)
        self.assertTrue(pq.is_empty())

        with self.assertRaises(IndexError):
            pq.pop()

    def test_emergency_room_simulation(self):
        er = EmergencyRoom()

        er.admit_patient(Patient("Patient-1", 3))
        er.admit_patient(Patient("Patient-2", 8))
        er.admit_patient(Patient("Patient-3", 5))

        self.assertEqual(len(er.treated_patients), 0)

        er.treat_patient()
        er.treat_patient()
        er.treat_patient()

        self.assertEqual(len(er.treated_patients), 3)

        # check order
        self.assertEqual(er.treated_patients[0].severity, 8)
        self.assertEqual(er.treated_patients[1].severity, 5)
        self.assertEqual(er.treated_patients[2].severity, 3)

        # shouldnt crash on empty
        er.treat_patient()


if __name__ == "__main__":
    unittest.main(verbosity=2)