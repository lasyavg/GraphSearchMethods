# coding=utf-8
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

class TestBasicSearch(unittest.TestCase):
    """Test the simple search algorithms: BFS, UCS, A*"""

    def setUp(self):
        """Romania map data from Russell and Norvig, Chapter 3."""
        with open('romania_graph.pickle', 'rb') as rom:
            romania = pickle.load(rom)
        self.romania = ExplorableGraph(romania)
        self.romania.reset_search()

    def test_bfs(self):
        """Test and visualize breadth-first search"""
        start = 'a'
        goal = 'u'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = breadth_first_search(self.romania, start, goal)

        self.draw_graph(self.romania, node_positions=node_positions,
                        start=start, goal=goal, path=path,
                        title='test_bfs blue=start, yellow=goal, green=explored')

    def test_bfs_num_explored(self):
        """Test BFS for correct path and number of explored nodes"""
        start = 'a'
        goal = 'n'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = breadth_first_search(self.romania, start, goal)

        # self.assertEqual(path, ['a', 's', 'f', 'b', 'u'])  # Check for correct path

        explored_nodes = sum(list(self.romania.explored_nodes.values()))
        print(self.romania.explored_nodes)
        print(sum(list(self.romania.explored_nodes.values())))
        # self.assertEqual(True, explored_nodes <= 10)  # Compare explored nodes to reference implementation

    def test_bfs_empty_path(self):
        start = "a"
        goal = "a"
        path = breadth_first_search(self.romania, start, goal)
        self.assertEqual([], path)

    def test_ucs(self):
        """TTest and visualize uniform-cost search"""
        start = 'a'
        goal = 'u'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = uniform_cost_search(self.romania, start, goal)

        self.draw_graph(self.romania, node_positions=node_positions,
                        start=start, goal=goal, path=path,
                        title='test_ucs blue=start, yellow=goal, green=explored')

    def test_ucs_num_explored(self):
        """Test UCS for correct path and number of explored nodes"""
        start = 'a'
        goal = 'u'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = uniform_cost_search(self.romania, start, goal)

        self.assertEqual(path, ['a', 's', 'r', 'p', 'b', 'u'])  # Check for correct path

        explored_nodes = sum(list(self.romania.explored_nodes.values()))
        self.assertEqual(explored_nodes, 13)  # Compare explored nodes to reference implementation

    def test_a_star(self):
        """Test and visualize A* search"""
        start = 'a'
        goal = 'u'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = a_star(self.romania, start, goal)

        self.draw_graph(self.romania, node_positions=node_positions,
                        start=start, goal=goal, path=path,
                        title='test_astar blue=start, yellow=goal, green=explored')

    def test_a_star_num_explored(self):
        """Test A* for correct path and number of explored nodes"""
        start = 'a'
        goal = 'u'

        node_positions = {n: self.romania.nodes[n]['pos'] for n in
                          self.romania.nodes.keys()}

        self.romania.reset_search()
        path = a_star(self.romania, start, goal)

        self.assertEqual(path, ['a', 's', 'r', 'p', 'b', 'u'])  # Check for correct path

        explored_nodes = sum(list(self.romania.explored_nodes.values()))
        self.assertEqual(explored_nodes, 8)  # Compare explored nodes to reference implementation

    @staticmethod
    def draw_graph(graph, node_positions=None, start=None, goal=None,
                   path=None, title=''):
        """Visualize results of graph search"""
        explored = [key for key in graph.explored_nodes if graph.explored_nodes[key] > 0]

        labels = {}
        for node in graph:
            labels[node] = node

        if node_positions is None:
            node_positions = networkx.spring_layout(graph)

        networkx.draw_networkx_nodes(graph, node_positions)
        networkx.draw_networkx_edges(graph, node_positions, style='dashed')
        networkx.draw_networkx_labels(graph, node_positions, labels)

        networkx.draw_networkx_nodes(graph, node_positions, nodelist=explored,
                                     node_color='g')
        edge_labels = networkx.get_edge_attributes(graph, 'weight')
        networkx.draw_networkx_edge_labels(graph, node_positions, edge_labels=edge_labels)

        if path is not None:
            edges = [(path[i], path[i + 1]) for i in range(0, len(path) - 1)]
            networkx.draw_networkx_edges(graph, node_positions, edgelist=edges,
                                         edge_color='b')

        if start:
            networkx.draw_networkx_nodes(graph, node_positions,
                                         nodelist=[start], node_color='b')

        if goal:
            networkx.draw_networkx_nodes(graph, node_positions,
                                         nodelist=[goal], node_color='y')

        plt.title(title)
        plt.plot()
        plt.show()