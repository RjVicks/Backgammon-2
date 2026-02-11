import unittest
import unittest.mock
import dice as d

class TestBoard(unittest.TestCase):

    def test_choose_dice(self):
        dice = d.Dice()
        with unittest.mock.patch(r'code#2.dice.choose_dice', return_value=('1', '3')):
            result = dice.choose_dice()
        self.assertTrue(result)


        
    

if __name__== '__main__':
    unittest.main()