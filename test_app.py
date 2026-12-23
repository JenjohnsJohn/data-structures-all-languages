import unittest
from app import MinHeap
class Tests(unittest.TestCase):
    def test_order_and_empty(self):
        heap=MinHeap()
        for value in [5,1,4,1,3]:heap.push(value)
        self.assertEqual([heap.pop() for _ in range(5)],[1,1,3,4,5])
        with self.assertRaises(IndexError):heap.pop()
if __name__=="__main__":unittest.main()
