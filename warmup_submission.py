# coding=utf-8
"""
This file is your main submission that will be graded against. Only copy-paste
code on the relevant classes included here. Do not add any classes or functions
to this file that are not part of the classes that we want.
"""

import heapq
import itertools
import os
import pickle
import math
import numpy as np


class PriorityQueue(object):
    """
    A queue structure where each element is served in order of priority.

    Elements in the queue are popped based on the priority with higher priority
    elements being served before lower priority elements.  If two elements have
    the same priority, they will be served in the order they were added to the
    queue.

    Traditionally priority queues are implemented with heaps, but there are any
    number of implementation options.

    (Hint: take a look at the module heapq)

    Attributes:
        queue (list): Nodes added to the priority queue.
    """

    def __init__(self):
        """Initialize a new Priority Queue."""

        self.queue = []
        self.items_dict = {}  # mapping of tasks to entries
        self.REMOVED = '<removed-node>'  # placeholder for a removed task
        self.counter = itertools.count()  # unique sequence count

    def pop(self):
        """
        Pop top priority node from queue.

        Returns:
            The node with the highest priority.
        """
        # while self.queue:
        #     priority, counter, node = heapq.heappop(self.queue)  #
        #     if node is not self.REMOVED:
        #         del self.items_dict[node]  # delete the item from mapping
        #         return node  # Return the item
        # raise KeyError('pop from an empty priority queue')
        # print(self.items_dict)
        while self.queue:
            priority, count, node = heapq.heappop(self.queue)
            if node is not self.REMOVED:
                path = node[1]
                if isinstance(path, list):
                    del self.items_dict[path[-1]]  # Remove the item from dictionary
                else:
                    if node in self.items_dict.keys():
                        del self.items_dict[node]  # Remove the item from dictionary
                return node

    def remove(self, key):
        """
        Remove a node from the queue.

        Hint: You might require this in ucs. However, you may
        choose not to use it or to define your own method.

        Args:
            node (tuple): The node to remove from the queue.
        """
        item = self.items_dict.pop(key)
        item[-1] = self.REMOVED

    def __iter__(self):
        """Queue iterator."""

        return iter(sorted(self.queue))

    def __str__(self):
        """Priority Queue to string."""

        return 'PQ:%s' % self.queue

    def append(self, node):
        """
        Append a node to the queue.

        Args:
            node: Comparable Object to be added to the priority queue.
        """
        #  Update if already present
        # if node[-1] in self.items_dict:
        #     self.remove(node)
        count = next(self.counter)
        priority = node[0]
        item = [priority, count, node]
        path = node[1]

        # if the second element in the tuple is a list use the last element as key in dictionary
        if isinstance(path, list):
            self.items_dict[path[-1]] = item  # making the last item in the path the key in dictionary
        else:
            self.items_dict[node] = item

        heapq.heappush(self.queue, item)
        # print(self.items_dict)

    def __contains__(self, key):
        """
        Containment Check operator for 'in'

        Args:
            key: The key to check for in the queue.

        Returns:
            True if key is found in queue, False otherwise.
        """
        if key in self.items_dict.keys():
            return True
        else:
            return False

        # return key in [n[-1] for n in self.queue]

    def __eq__(self, other):
        """
        Compare this Priority Queue with another Priority Queue.

        Args:
            other (PriorityQueue): Priority Queue to compare against.

        Returns:
            True if the two priority queues are equivalent.
        """

        return self.queue == other.queue

    def size(self):
        """
        Get the current size of the queue.

        Returns:
            Integer of number of items in queue.
        """
        return len(self.queue)

    def is_queue_empty(self):
        if len(self.items_dict) == 0:
            return False
        else:
            return True

    def clear(self):
        """Reset queue to empty (no nodes)."""

        self.queue = []

    def top(self):
        """
        Get the top item in the queue.

        Returns:
            The first item stored in teh queue.
        """

        return self.queue[0]

    def get_item(self, key):
        priority, count, node = self.items_dict[key]
        return priority, node


def null_heuristic(graph, v, goal):
    """
    Null heuristic used as a base line.
    Args:
        graph (ExplorableGraph): Undirected graph to search.
        v (str): Key for the node to calculate from.
        goal (str): Key for the end node to calculate to.
    Returns:
        0
    """

    return 0


def get_path_cost(graph, path_sequence=[]):
    path_cost = 0
    if len(path_sequence) == 1:
        path_cost = 0
    else:
        for i in range(len(path_sequence) - 1):
            path_cost = path_cost + graph.get_edge_weight(path_sequence[i], path_sequence[i + 1])

    return path_cost


def euclidean_dist_heuristic(graph, v, goal):
    """
    Warm-up exercise: Implement the euclidean distance heuristic.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        v (str): Key for the node to calculate from.
        goal (str): Key for the end node to calculate to.

    Returns:
        Euclidean distance between `v` node and `goal` node
    """
    # # graph.nodes[n]['pos']
    node_1 = np.array(graph.nodes[v]['pos'])
    node_2 = np.array(graph.nodes[goal]['pos'])
    #
    distance = np.linalg.norm(node_1 - node_2)
    # print("Euclidean distance:", distance)
    return distance


def breadth_first_search(graph, start, goal):
    """
    Warm-up exercise: Implement breadth-first-search.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    path = []  # List of states explored in sequence
    frontier = PriorityQueue()  # Queue of lists of paths that are to be expanded next
    explored = []  # List of states that were expanded already

    # If start and end are the same return empty list
    if start == goal:
        return []

    # Add start to the frontier
    path.append(start)
    frontier.append((0, path))  # Add starting state to the frontier with priority as the state name

    # Until frontier is not empty
    while frontier.is_queue_empty():
        # Get the path from frontier
        # print("Frontier:", frontier.queue)
        # print("dictionary: ", frontier.items_dict)

        (path_cost, path_to_be_expanded) = frontier.pop()  # choose the first sequence and remove it from frontier
        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path
        # print("Explored:", explored)
        # print("State to be expanded:", state_to_be_expanded)
        explored.append(state_to_be_expanded)  # Add to explored list once all the actions of the state are explored
        actions = graph.neighbors(state_to_be_expanded)  # Get the next paths to be expanded
        actions = sorted(actions)
        for each_action in actions:
            # print(graph.explored_nodes)
            # If that node is already explored or if it is in frontier do nothing

            if each_action not in explored:
                if not frontier.__contains__(each_action):
                    # Create a new sequence with the new state added to the path and add it to frontier
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    if each_action == goal:
                        # print("Length", len(graph.explored_nodes), "values:", graph.explored_nodes)
                        # print(sum(list(graph.explored_nodes.values())))
                        # print(explored)
                        # print("Result:", new_state_path)
                        return new_state_path

                    frontier.append((len(new_state_path), new_state_path))


def uniform_cost_search(graph, start, goal):
    """
    Warm-up exercise: Implement uniform_cost_search.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    path = []  # List of states explored in sequence
    frontier = PriorityQueue()  # Queue of lists of paths that are to be expanded next
    explored = []  # List of states that were expanded already

    # If start and end are the same return empty list
    if start == goal:
        return []

    # Add start to the frontier
    path.append(start)
    # Add starting state to the frontier with priority as the state name
    frontier.append((0, path))

    # Until frontier is not empty
    while frontier.is_queue_empty():
        # Get the path from frontier
        # print("Frontier:", frontier.queue)

        (path_cost, path_to_be_expanded) = frontier.pop()  # choose the first sequence and remove it from frontier

        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path

        if state_to_be_expanded == goal:  # Return the result here
            # print("Final path:", path_to_be_expanded)
            return path_to_be_expanded

        # print("State chosen:", path_cost, path_to_be_expanded)
        # print("Explored:", explored)
        # print("State to be expanded:", state_to_be_expanded)
        explored.append(state_to_be_expanded)  # Add to explored list before exploring the node
        actions = graph[state_to_be_expanded]  # Get the next paths to be expanded

        for each_action in actions:
            # If that node is already explored or if it is in frontier do nothing
            if each_action not in explored:
                if frontier.__contains__(each_action):
                    #  If it in frontier get the current cost of the node
                    #  If current cost < cost from frontier replace the current node with this
                    new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded,
                                                                                                 each_action)
                    existing_cost = frontier.get_item(each_action)[0]
                    # print("Existing cost", existing_cost, " New cost:", new_path_cost)
                    if existing_cost > new_path_cost:
                        # print("Replace the existing item in frontier")
                        frontier.remove(each_action)
                        new_state_path = list(path_to_be_expanded)
                        new_state_path.append(each_action)
                        frontier.append((new_path_cost, new_state_path))
                else:
                    #  Create a new sequence with the new state added to the path and add it to frontier
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded,
                                                                                                 each_action)
                    frontier.append((new_path_cost, new_state_path))


def a_star(graph, start, goal, heuristic=euclidean_dist_heuristic):
    """
    Warm-up exercise: Implement A* algorithm.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.
        heuristic: Function to determine distance heuristic.
            Default: euclidean_dist_heuristic.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    path = []  # List of states explored in sequence
    frontier = PriorityQueue()  # Queue of lists of paths that are to be expanded next
    explored = []  # List of states that were expanded already

    # If start and end are the same return empty list
    if start == goal:
        return []

    # Add start to the frontier
    path.append(start)
    # Add starting state to the frontier with priority as the state name
    frontier.append((0, path))

    # Until frontier is not empty
    while frontier.is_queue_empty():
        # Get the path from frontier
        # print("Frontier:", frontier.queue)

        path_cost, path_to_be_expanded = frontier.pop()  # choose the first sequence and remove it from frontier

        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path

        if state_to_be_expanded == goal:  # Return the result here
            # print("Final path:", path_to_be_expanded)
            return path_to_be_expanded

        # print("State chosen:", path_cost, path_to_be_expanded)
        # print("Explored:", explored)
        # print("State to be expanded:", state_to_be_expanded)
        explored.append(state_to_be_expanded)  # Add to explored list before exploring the node
        actions = graph[state_to_be_expanded]  # Get the next paths to be expanded

        for each_action in actions:
            # If that node is already explored or if it is in frontier do nothing
            if each_action not in explored:
                if frontier.__contains__(each_action):
                    #  If it in frontier get the current cost of the node
                    #  If current cost < cost from frontier replace the current node with this
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    new_path_cost = get_path_cost(graph, new_state_path) + heuristic(graph, each_action, goal)
                    existing_cost = frontier.get_item(each_action)[0]
                    # print("Existing cost", existing_cost, " New cost:", new_path_cost)
                    if existing_cost > new_path_cost:
                        # print("Replace the existing item in frontier")
                        frontier.remove(each_action)
                        frontier.append((new_path_cost, new_state_path))
                else:
                    #  Create a new sequence with the new state added to the path and add it to frontier
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    new_path_cost = get_path_cost(graph, new_state_path) + heuristic(graph, each_action, goal)
                    frontier.append((new_path_cost, new_state_path))


def bidirectional_ucs(graph, start, goal):
    """
    Exercise 1: Bidirectional Search.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    # TODO: finish this function!
    raise NotImplementedError


def bidirectional_a_star(graph, start, goal,
                         heuristic=euclidean_dist_heuristic):
    """
    Exercise 2: Bidirectional A*.

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.
        heuristic: Function to determine distance heuristic.
            Default: euclidean_dist_heuristic.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    # TODO: finish this function!
    raise NotImplementedError


def tridirectional_search(graph, goals):
    """
    Exercise 3: Tridirectional UCS Search

    See README.MD for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        goals (list): Key values for the 3 goals

    Returns:
        The best path as a list from one of the goal nodes (including both of
        the other goal nodes).
    """
    # TODO: finish this function
    raise NotImplementedError


def tridirectional_upgraded(graph, goals, heuristic=euclidean_dist_heuristic, landmarks=None):
    """
    Exercise 4: Upgraded Tridirectional Search

    See README.MD for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        goals (list): Key values for the 3 goals
        heuristic: Function to determine distance heuristic.
            Default: euclidean_dist_heuristic.
        landmarks: Iterable containing landmarks pre-computed in compute_landmarks()
            Default: None

    Returns:
        The best path as a list from one of the goal nodes (including both of
        the other goal nodes).
    """
    # TODO: finish this function
    raise NotImplementedError


def return_your_name():
    """Return your name from this function"""
    return "Lasya Gandham"


def compute_landmarks(graph):
    """
    Feel free to implement this method for computing landmarks. We will call
    tridirectional_upgraded() with the object returned from this function.

    Args:
        graph (ExplorableGraph): Undirected graph to search.

    Returns:
    List with not more than 4 computed landmarks.
    """
    return None


def custom_heuristic(graph, v, goal):
    """
       Feel free to use this method to try and work with different heuristics and come up with a better search algorithm.
       Args:
           graph (ExplorableGraph): Undirected graph to search.
           v (str): Key for the node to calculate from.
           goal (str): Key for the end node to calculate to.
       Returns:
           Custom heuristic distance between `v` node and `goal` node
       """
    pass


# Extra Credit: Your best search method for the race
def custom_search(graph, start, goal, data=None):
    """
    Race!: Implement your best search algorithm here to compete against the
    other student agents.

    If you implement this function and submit your code to Gradescope, you'll be
    registered for the Race!

    See README.md for exercise description.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        start (str): Key for the start node.
        goal (str): Key for the end node.
        data :  Data used in the custom search.
            Will be passed your data from load_data(graph).
            Default: None.

    Returns:
        The best path as a list from the start and goal nodes (including both).
    """

    # TODO: finish this function!
    raise NotImplementedError


def load_data(graph, time_left):
    """
    Feel free to implement this method. We'll call it only once
    at the beginning of the Race, and we'll pass the output to your custom_search function.
    graph: a networkx graph
    time_left: function you can call to keep track of your remaining time.
        usage: time_left() returns the time left in milliseconds.
        the max time will be 10 minutes.

    * To get a list of nodes, use graph.nodes()
    * To get node neighbors, use graph.neighbors(node)
    * To get edge weight, use graph.get_edge_weight(node1, node2)
    """

    # nodes = graph.nodes()
    return None


def haversine_dist_heuristic(graph, v, goal):
    """
    Note: This provided heuristic is for the Atlanta race.

    Args:
        graph (ExplorableGraph): Undirected graph to search.
        v (str): Key for the node to calculate from.
        goal (str): Key for the end node to calculate to.

    Returns:
        Haversine distance between `v` node and `goal` node
    """

    # Load latitude and longitude coordinates in radians:
    vLatLong = (math.radians(graph.nodes[v]["pos"][0]), math.radians(graph.nodes[v]["pos"][1]))
    goalLatLong = (math.radians(graph.nodes[goal]["pos"][0]), math.radians(graph.nodes[goal]["pos"][1]))

    # Now we want to execute portions of the formula:
    constOutFront = 2 * 6371  # Radius of Earth is 6,371 kilometers
    term1InSqrt = (math.sin((goalLatLong[0] - vLatLong[0]) / 2)) ** 2  # First term inside sqrt
    term2InSqrt = math.cos(vLatLong[0]) * math.cos(goalLatLong[0]) * (
            (math.sin((goalLatLong[1] - vLatLong[1]) / 2)) ** 2)  # Second term
    return constOutFront * math.asin(math.sqrt(term1InSqrt + term2InSqrt))  # Straight application of formula
