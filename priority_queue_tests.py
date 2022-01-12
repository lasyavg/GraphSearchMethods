import pickle
import random
import unittest

import matplotlib.pyplot as plt
import networkx

from explorable_graph import ExplorableGraph
from submission import PriorityQueue, a_star, bidirectional_a_star, \
    bidirectional_ucs, breadth_first_search, uniform_cost_search, haversine_dist_heuristic, \
    tridirectional_upgraded, custom_heuristic
from visualize_graph import plot_search


class TestPriorityQueue(unittest.TestCase):
    """Test Priority Queue implementation"""

    def test_append_and_pop(self):
        """Test the append and pop functions"""
        queue = PriorityQueue()
        temp_list = []

        for _ in range(10):
            a = random.randint(0, 10000)
            queue.append((a, 'a'))
            temp_list.append(a)

        print(queue)
        temp_list = sorted(temp_list)

        for item in temp_list:
            popped = queue.pop()
            print(popped)
            self.assertEqual(item, popped[0])

    def test_fifo_property(self):
        "Test the fifo property for nodes with same priority"
        queue = PriorityQueue()
        temp_list = [(1, 'b'), (1, 'c'), (1, 'a'), (1, 'a')]

        for node in temp_list:
            queue.append(node)

        print(queue)

        for expected_node in temp_list:
            actual_node = queue.pop()
            print(actual_node)
            self.assertEqual(expected_node[-1], actual_node[-1])