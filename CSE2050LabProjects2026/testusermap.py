# Alondra Martinez
# Homework 3 
# User Database

import unittest
from usermap import UserMap, PasswordError

class TestUserMap(unittest.TestCase):
    def test_nuggets_lineup(self):
        um = UserMap()
        
        # add the core lineup
        um.add_user("jokic", "sombor_shuffle")
        um.add_user("murray", "blue_arrrrow")
        um.add_user("gordon", "50_point_dunk")
        #the big 3 
        
        self.assertEqual(len(um), 3)
        self.assertTrue("jokic" in um)
        
    def test_password_update_and_security(self):
        um = UserMap()
        um.add_user("jokic", "2023_mvp")
        # soon to be 2026 mvp cause hes the GOAT # jokic glazer #hes the best #denver nuggets #nba champs 2026 #jokic mvp 2026 #jokic mvp 2027 #jokic mvp 2028 #jokic mvp 2029 #jokic mvp 2030
        # im so tired and im sorry for my rambling but the GOAT deserves all the praise and love in the world and i will never stop loving him and his amazingness and his greatness and his beauty and his kindness and his humbleness and his everything #jokic is love #jokic is life #jokic is the GOAT #jokic mvp 2026 #jokic mvp 2027 #jokic mvp 2028 #jokic mvp 2029 #jokic mvp 2030
        
        # updating the password for the GOAT
        um.update_password("jokic", "2023_mvp", "2026_NBA_Champs_Denver")
        
        # trying to update again but with the old (wrong) password should fail
        with self.assertRaises(PasswordError):
            um.update_password("jokic", "2023_mvp", "invalid_attempt")
            
        # check if we can get the record by username
        record = um["jokic"]
        self.assertEqual(record.username, "jokic")

if __name__ == "__main__":
    unittest.main()