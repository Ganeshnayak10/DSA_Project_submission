import unittest
from dsa.linked_list import LinkedList
from dsa.hash_table import HashTable
from dsa.stack import Stack
from dsa.queue_ds import Queue
from dsa.searching import linear_search
from dsa.sorting import bubble_sort, insertion_sort
from dsa.matching import build_category_index, find_matches

class TestCampusFindDSA(unittest.TestCase):
    def test_linked_list_add_and_traverse(self):
        ll=LinkedList(); ll.append({"id":1}); ll.append({"id":2})
        self.assertEqual([x["id"] for x in ll.to_list()],[1,2])
        self.assertEqual(ll.find_by_id(2)["id"],2)

    def test_hash_table_collision_update_and_missing(self):
        ht=HashTable(capacity=1)
        ht.set("id1","A"); ht.set("id2","B")
        self.assertEqual(ht.get("id1"),"A")
        self.assertEqual(ht.get("id2"),"B")
        ht.set("id1","C"); self.assertEqual(ht.get("id1"),"C")
        self.assertIsNone(ht.get("missing"))
        self.assertTrue(ht.delete("id2")); self.assertFalse(ht.contains("id2"))

    def test_linear_search_duplicate_and_missing(self):
        rows=[{"name":"Blue Bottle","category":"Bottle"},{"name":"Blue Bottle","category":"Bottle"}]
        self.assertEqual(len(linear_search(rows,"blue")),2)
        self.assertEqual(linear_search(rows,"not-here"),[])

    def test_sort_algorithms_same_result(self):
        rows=[{"name":"Z"},{"name":"A"},{"name":"M"}]
        expected=["A","M","Z"]
        self.assertEqual([x["name"] for x in bubble_sort(rows)[0]],expected)
        self.assertEqual([x["name"] for x in insertion_sort(rows)[0]],expected)

    def test_empty_stack_and_lifo(self):
        s=Stack(); self.assertTrue(s.is_empty())
        with self.assertRaises(IndexError): s.pop()
        s.push("first"); s.push("last"); self.assertEqual(s.pop(),"last")

    def test_empty_queue_and_fifo(self):
        q=Queue(); self.assertTrue(q.is_empty())
        with self.assertRaises(IndexError): q.dequeue()
        q.enqueue("first"); q.enqueue("second"); self.assertEqual(q.dequeue(),"first")

    def test_hash_category_match_and_explanation(self):
        lost={"name":"Samsung Galaxy","category":"Electronics","location":"Library","date":"2026-12-27","report_type":"lost"}
        found={"name":"Samsung phone","category":"electronics","location":"Library","date":"2026-12-27","report_type":"found","status":"active"}
        index=build_category_index([lost,found])
        result=find_matches(lost,index)
        self.assertEqual(len(result),1)
        self.assertIn("same category",result[0]["reasons"])
        self.assertIn("similar item name",result[0]["reasons"])

if __name__ == "__main__":
    unittest.main()
