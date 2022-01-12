# coding=utf-8
"""
This file is your main submission that will be graded against. Only copy-paste
code on the relevant classes included here. Do not add any classes or functions
to this file that are not part of the classes that we want.
"""
import collections
import heapq
import itertools
import os
import pickle
import math
import random
from collections import deque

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
        # #####print(self.items_dict)
        while self.queue:
            priority, count, node = heapq.heappop(self.queue)
            if node is not self.REMOVED:
                path = node[-1]
                if isinstance(path, list):
                    if (count, path[-1]) in self.items_dict.keys():
                        del self.items_dict[(count, path[-1])]  # Remove the item from dictionary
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
        # #print("Items in queue dictionary: ", self.items_dict.keys())
        # #print(self.items_dict.values())
        dictionary_keys = list(self.items_dict.keys())
        for item in dictionary_keys:
            if key == item[1]:
                item = self.items_dict.pop(item)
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
        path = node[-1]

        # if the second element in the tuple is a list use the last element as key in dictionary
        if isinstance(path, list):
            self.items_dict[(count, path[-1])] = item  # making the last item in the path the key in dictionary
        else:
            self.items_dict[node] = item

        heapq.heappush(self.queue, item)
        # #####print(self.items_dict)

    def __contains__(self, key):
        """
        Containment Check operator for 'in'

        Args:
            key: The key to check for in the queue.

        Returns:
            True if key is found in queue, False otherwise.
        """
        # keys = self.items_dict.keys()
        #
        # for item in keys:
        #     if item[1] == key:
        #         return True
        #
        # return False

        for item in self.items_dict.keys():
            if key == item[1]:
                return True

        return False

        # if key in self.items_dict.keys():
        #     return True
        # else:
        #     return False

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
        # #print("Items in dictionary at this queue empty point: ", self.items_dict.values())
        # #print("Items in queue: ", self.queue)
        if not self.items_dict:
            return True
        else:
            return False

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

        for item in self.items_dict.keys():
            if key == item[1]:
                priority, count, node = self.items_dict[item]
                return priority, node

    def get_items(self):
        tuple_list = list(self.items_dict.keys())
        first_tuple_elements = [a_tuple[-1] for a_tuple in tuple_list]

        return first_tuple_elements

        return self.items_dict.keys()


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
            # ####print(path_sequence, i)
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
    # #####print("Euclidean distance:", distance)
    return distance


def landmarks_heuristic(graph, v, goal, landmarks_values):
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
    #  distance from landmark to node - distance from landmark to goal, return max

    new_dictionary = {}
    for each_item in landmarks_values:
        # print(each_item)
        for entry in each_item.keys():
            new_dictionary[entry] = each_item[entry]

    # print(new_dictionary)

    best_val = 0
    for item in new_dictionary.keys():
        distances = new_dictionary[item]
        temp_distance = abs(distances[v] - distances[goal])
        # print("temp distance",v, goal,item, temp_distance)
        if temp_distance > best_val:
            best_val = temp_distance

    return best_val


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
    while not frontier.is_queue_empty():
        # Get the path from frontier
        # #("Frontier:", frontier.queue)
        # #####print("dictionary: ", frontier.items_dict)

        (path_cost, path_to_be_expanded) = frontier.pop()  # choose the first sequence and remove it from frontier
        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path
        # #####print("Explored:", explored)
        # #####print("State to be expanded:", state_to_be_expanded)
        explored.append(state_to_be_expanded)  # Add to explored list once all the actions of the state are explored
        actions = graph.neighbors(state_to_be_expanded)  # Get the next paths to be expanded
        actions = sorted(actions)
        for each_action in actions:
            # #####print(graph.explored_nodes)
            # If that node is already explored or if it is in frontier do nothing

            if each_action not in explored:
                if not frontier.__contains__(each_action):
                    # Create a new sequence with the new state added to the path and add it to frontier
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    if each_action == goal:
                        # #####print("Length", len(graph.explored_nodes), "values:", graph.explored_nodes)
                        # #####print(sum(list(graph.explored_nodes.values())))
                        # #####print(explored)
                        # #####print("Result:", new_state_path)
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
    while not frontier.is_queue_empty():
        # Get the path from frontier
        # #####print("Frontier:", frontier.queue)

        (path_cost, path_to_be_expanded) = frontier.pop()  # choose the first sequence and remove it from frontier

        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path

        if state_to_be_expanded == goal:  # Return the result here
            # #####print("Final path:", path_to_be_expanded)
            return path_to_be_expanded

        # #####print("St
        # ate chosen:", path_cost, path_to_be_expanded)
        # #####print("Explored:", explored)
        # #####print("State to be expanded:", state_to_be_expanded)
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
                    # #####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                    if existing_cost > new_path_cost:
                        # #####print("Replace the existing item in frontier")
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
    while not frontier.is_queue_empty():
        # Get the path from frontier
        # #####print("Frontier:", frontier.queue)
        path_cost, path_to_be_expanded = frontier.pop()  # choose the first sequence and remove it from frontier

        state_to_be_expanded = path_to_be_expanded[-1]  # Get the last state from the path

        if state_to_be_expanded == goal:  # Return the result here
            # #####print("Final path:", path_to_be_expanded)
            return path_to_be_expanded

        # #####print("State chosen:", path_cost, path_to_be_expanded)
        # #####print("Explored:", explored)
        # #####print("State to be expanded:", state_to_be_expanded)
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
                    # #####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                    if existing_cost > new_path_cost:
                        # #####print("Replace the existing item in frontier")
                        frontier.remove(each_action)
                        frontier.append((new_path_cost, new_state_path))
                else:
                    #  Create a new sequence with the new state added to the path and add it to frontier
                    new_state_path = list(path_to_be_expanded)
                    new_state_path.append(each_action)
                    new_path_cost = get_path_cost(graph, new_state_path) + heuristic(graph, each_action, goal)
                    frontier.append((new_path_cost, new_state_path))


def check_explored_states(state, explored):
    if state in explored.keys():
        return True
    else:
        return False


def get_crossover_states(frontier_a, explored_a, explored_b):
    crossover_set = set(list(frontier_a.get_items()) + list(explored_a.keys()))
    crossover_items = crossover_set.intersection(list(explored_b.keys()))
    return crossover_items


def get_crossover_states_new(frontier_a, explored_a, explored_b, frontier_b):
    crossover_set = set(list(frontier_a.get_items()) + list(explored_a.keys()))
    crossover_items = crossover_set.intersection(list(explored_b.keys()) + list(frontier_b.get_items()))
    return crossover_items


def get_best_crossover_item_new(graph, crossover_items, frontier_a, explored_a, explored_b, frontier_b, frontier_node,
                                goal, common_dictionary):
    temp_cost = float('inf')

    for crossover_item in crossover_items:
        if frontier_a.__contains__(crossover_item):
            path_dict_a = common_dictionary[frontier_node]['path_dictionary']
            path_a = path_dict_a[tuple(sorted((frontier_node, crossover_item)))][0]
        else:
            path_a = deepcopy(explored_a[crossover_item])

        if frontier_b.__contains__(crossover_item):
            path_dict_b = common_dictionary[goal]['path_dictionary']
            path_b = path_dict_b[tuple(sorted((goal, crossover_item)))][0]
        else:
            path_b = deepcopy(explored_b[crossover_item])

        path_a_cost = get_path_cost(graph, path_a)  # Cost 1
        path_b_cost = get_path_cost(graph, path_b)  # Cost 2
        total_cost = path_a_cost + path_b_cost  # total cost of the path

        if total_cost < temp_cost:
            best_cost, item, best_path_a, best_path_b = total_cost, crossover_item, path_a, path_b
            temp_cost = total_cost

    # #print(item, best_path_a, best_path_b)
    return item, best_path_a, best_path_b


def add_to_frontier(graph, frontier, frontier_node, each_action, new_path_cost, new_state_path, goal):
    frontier.append((new_path_cost, frontier_node, goal, new_state_path))


def get_path_for_item(crossover_item, path_f, path_b):
    path_f.remove(crossover_item)
    path_b.reverse()
    # #####print(path_f + path_b)
    return path_f + path_b


def get_path_with_common_item(state_to_be_expanded, path_a, path_b):
    # Get indexes of elements in the path
    path_b.remove(state_to_be_expanded)
    path_b.reverse()
    return path_a + path_b


def expand_frontier(graph, state_to_be_expanded, path_to_be_expanded, goal, frontier_a, explored_a, heuristic):
    actions = graph[state_to_be_expanded]
    for each_action in actions:
        # If that node is already explored or if it is in frontier do nothing
        if each_action not in explored_a.keys():
            new_state_path = list(path_to_be_expanded)
            new_state_path.append(each_action)
            new_path_cost = get_path_cost(graph, new_state_path) + heuristic(graph, each_action, goal)

            if frontier_a.__contains__(each_action):
                existing_cost = frontier_a.get_item(each_action)[0]
                # #####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                if new_path_cost < existing_cost:
                    # #####print("Replace the existing item in frontier", each_action)
                    frontier_a.remove(each_action)
                    frontier_a.append((new_path_cost, new_state_path))
            else:
                #  Create a new sequence with the new state added to the path and add it to frontier
                frontier_a.append((new_path_cost, new_state_path))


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

    # If start and goal are the same return empty list
    if start == goal:
        return []

    no_good_paths_start, no_good_paths_goal = False, False

    #  Setup initial values
    frontier_start, explored_start, path_cost_cutoff_start = PriorityQueue(), {}, float('inf')
    frontier_goal, explored_goal, path_cost_cutoff_goal = PriorityQueue(), {}, float('inf')
    result = {}
    frontier_start.append((0, [start]))
    frontier_goal.append((0, [goal]))

    # Until both the frontiers are not empty
    while not frontier_start.is_queue_empty() or not frontier_goal.is_queue_empty():

        if no_good_paths_start and no_good_paths_goal:
            # #####print("Final Path", result[goal])
            return result[goal]

        if not frontier_start.is_queue_empty():
            (path_cost, path_to_be_expanded) = frontier_start.pop()
            minimum_forward_cost = path_cost

            #  Cutoff bound for forward search
            if path_cost < path_cost_cutoff_start:
                state_to_be_expanded = path_to_be_expanded[-1]
                explored_start[state_to_be_expanded] = path_to_be_expanded

                if check_explored_states(state_to_be_expanded, explored_goal):
                    # #####print("Intersecting Explored nodes found", state_to_be_expanded,
                    #       explored_goal[state_to_be_expanded])
                    # path_from_goal = explored_goal[state_to_be_expanded]
                    # complete_path_cost = path_cost + get_path_cost(graph, path_from_goal)
                    # # #####print("New path cost", complete_path_cost)
                    # path_from_goal.reverse()
                    # path_to_be_expanded.remove(state_to_be_expanded)
                    # path_to_be_expanded.extend(path_from_goal)

                    #  Get cross over points explored_start
                    # union of goal frontier + union of explored goal
                    # #####print(frontier_start.get_items())
                    # #####print(explored_start.keys())
                    # #####print(explored_goal.keys())
                    crossover_list = list(frontier_start.get_items())
                    crossover_list.extend(list(explored_start.keys()))
                    crossover_set = set(crossover_list)
                    crossover_items = crossover_set.intersection(list(explored_goal.keys()))

                    # #####print("Cross over items :", crossover_items)

                    #  Lets get the best cost path out of cross over items
                    if len(crossover_items) != 0:
                        temp_cost = float('inf')
                        for each_item in crossover_items:
                            if frontier_start.__contains__(each_item):
                                path_s_cost, (_, path_s) = frontier_start.get_item(each_item)
                            else:
                                path_s = explored_start[each_item]
                                path_s_cost = get_path_cost(graph, path_s)

                            path_g = explored_goal[each_item]

                            path_cost_s_g = path_s_cost + get_path_cost(graph, path_g)
                            # #####print(path_g)
                            path_s.remove(each_item)
                            path_g.reverse()
                            # #####print("reverse", path_g)
                            path_s.extend(path_g)

                            path_s_g = path_s
                            # #####print(path_s_g)
                            # #####print(each_item, path_cost_s_g)
                            if path_cost_s_g < temp_cost:
                                best_cost, best_path = path_cost_s_g, path_s_g
                                temp_cost = path_cost_s_g

                        # #####print("Best", best_path, best_cost)
                        return best_path

                    #  If we have a complete path already added in our result dictionary
                    #  compare the costs replace the existing one if the new path is better
                    #  else ignore this search
                    # if goal in result.keys():
                    #     previous_path_cost = get_path_cost(graph, result[goal])
                    #     if best_cost < previous_path_cost:
                    #         result[goal] = best_path
                    #         path_cost_cutoff_start = best_cost  # this is the cutoff for frontier start items
                    #     # else:
                    #     #     #####print(result[goal])
                    #     #     #####print("Worse path than before ignored", complete_path_cost, previous_path_cost)
                    # else:
                    #     #  First complete path found
                    #     result[goal] = best_path
                    #     # #####print("Result",result)
                    #     path_cost_cutoff_start = best_cost
                else:
                    #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                    actions_start = graph[state_to_be_expanded]  # Get the next paths to be expanded

                    # #####print("Iterating over: ", actions_start)
                    for each_action in actions_start:
                        # If that node is already explored or if it is in frontier do nothing
                        if each_action not in explored_start.keys():
                            if frontier_start.__contains__(each_action):
                                #  If it in frontier get the current cost of the node
                                #  If current cost < cost from frontier replace the current node with this
                                new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded, each_action)
                                existing_cost = frontier_start.get_item(each_action)[0]
                                # #####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                                if new_path_cost < existing_cost:
                                    # #####print("Replace the existing item in frontier", each_action)
                                    frontier_start.remove(each_action)
                                    new_state_path = list(path_to_be_expanded)
                                    new_state_path.append(each_action)
                                    frontier_start.append((new_path_cost, new_state_path))
                                # else:
                                #     #####print("existing cost is better not adding to frontier", new_path_cost,
                                #           existing_cost)
                            else:
                                #  Create a new sequence with the new state added to the path and add it to frontier
                                new_state_path = list(path_to_be_expanded)
                                new_state_path.append(each_action)
                                new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded, each_action)
                                frontier_start.append((new_path_cost, new_state_path))
            else:
                no_good_paths_start = True  # don't have to search frontier if this flag is true

        #  Backward search
        if not frontier_goal.is_queue_empty():

            (path_cost, path_to_be_expanded) = frontier_goal.pop()
            minimum_backward_cost = path_cost

            #  Cutoff bound for forward search
            if path_cost < path_cost_cutoff_goal:
                state_to_be_expanded = path_to_be_expanded[-1]
                explored_goal[state_to_be_expanded] = path_to_be_expanded

                if check_explored_states(state_to_be_expanded, explored_start):
                    # #####print("Intersecting Explored nodes found", state_to_be_expanded, explored_start)
                    # path_from_start = explored_start[state_to_be_expanded]
                    # complete_path_cost = path_cost + get_path_cost(graph, path_from_start)
                    # path_to_be_expanded.reverse()
                    # path_from_start.remove(state_to_be_expanded)
                    # path_from_start.extend(path_to_be_expanded)
                    #
                    # #  If we have a complete path already added in our result dictionary
                    # #  compare the costs replace the existing one if the new path is better
                    # #  else ignore this search
                    # if goal in result.keys():
                    #     previous_path_cost = get_path_cost(graph, result[goal])
                    #     if complete_path_cost < previous_path_cost:
                    #         result[goal] = path_from_start
                    #         path_cost_cutoff_goal = path_cost  # this is the cutoff for frontier start items
                    #     # else:
                    #     #     #####print("Worse path than before ignored", complete_path_cost, previous_path_cost)
                    # else:
                    #     #  First complete path found
                    #     result[goal] = path_from_start
                    #     path_cost_cutoff_goal = path_cost
                    #  Get cross over points explored_start
                    # union of goal frontier + union of explored goal
                    # #####print(frontier_goal.get_items())
                    # #####print(explored_goal.keys())
                    # #####print(explored_start.keys())
                    crossover_list = list(frontier_goal.get_items())
                    crossover_list.extend(list(explored_goal.keys()))
                    crossover_set = set(crossover_list)
                    crossover_items = crossover_set.intersection(list(explored_start.keys()))

                    # #####print("Cross over items :", crossover_items)

                    #  Lets get the best cost path out of cross over items
                    if len(crossover_items) != 0:
                        temp_cost = float('inf')
                        for each_item in crossover_items:
                            if frontier_goal.__contains__(each_item):
                                path_g_cost, (_, path_g) = frontier_goal.get_item(each_item)
                            else:
                                path_g = explored_goal[each_item]
                                path_g_cost = get_path_cost(graph, path_g)

                            path_s = explored_start[each_item]

                            path_cost_s_g = path_g_cost + get_path_cost(graph, path_s)
                            # #####print(path_g)
                            path_s.remove(each_item)
                            path_g.reverse()
                            # #####print("reverse", path_g)
                            path_s.extend(path_g)

                            path_s_g = path_s
                            # #####print(path_s_g)
                            # #####print(each_item, path_cost_s_g)
                            if path_cost_s_g < temp_cost:
                                best_cost, best_path = path_cost_s_g, path_s_g
                                temp_cost = path_cost_s_g

                        # #####print("Best", best_path, best_cost)
                        return best_path




                else:
                    #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                    actions_goal = graph[state_to_be_expanded]  # Get the next paths to be expanded

                    # #####print("Iterating over: ", actions_start)
                    for each_action in actions_goal:
                        # If that node is already explored or if it is in frontier do nothing
                        if each_action not in explored_goal.keys():
                            if frontier_goal.__contains__(each_action):
                                #  If it in frontier get the current cost of the node
                                #  If current cost < cost from frontier replace the current node with this
                                new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded, each_action)
                                existing_cost = frontier_goal.get_item(each_action)[0]
                                # #####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                                if new_path_cost < existing_cost:
                                    # #####print("Replace the existing item in frontier", each_action)
                                    frontier_goal.remove(each_action)
                                    new_state_path = list(path_to_be_expanded)
                                    new_state_path.append(each_action)
                                    frontier_goal.append((new_path_cost, new_state_path))
                                # else:
                                #     #####print("existing cost is better not adding to frontier", new_path_cost,
                                #           existing_cost)
                            else:
                                #  Create a new sequence with the new state added to the path and add it to frontier
                                new_state_path = list(path_to_be_expanded)
                                new_state_path.append(each_action)
                                new_path_cost = path_cost + graph.get_edge_weight(state_to_be_expanded, each_action)
                                frontier_goal.append((new_path_cost, new_state_path))
            else:
                no_good_paths_goal = True  # don't have to search frontier if this flag is true

    # #####print("Final Result:", result[goal])
    return result[goal]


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
    # If start and goal are the same return empty list
    if start == goal:
        return []

    #  Setup initial values
    frontier_start, explored_start = PriorityQueue(), {}
    frontier_goal, explored_goal = PriorityQueue(), {}
    frontier_start.append((0, [start]))
    frontier_goal.append((0, [goal]))

    # Until both the frontiers are not empty
    while not frontier_start.is_queue_empty() or not frontier_goal.is_queue_empty():

        #  Forward search
        if not frontier_start.is_queue_empty():
            (path_cost, path_to_be_expanded) = frontier_start.pop()
            state_to_be_expanded = path_to_be_expanded[-1]
            explored_start[state_to_be_expanded] = path_to_be_expanded

            # ####print(frontier_start)

            if check_explored_states(state_to_be_expanded, explored_goal):
                crossover_items = get_crossover_states(frontier_start, explored_start, explored_goal)

                # #####print("Cross over items :", crossover_items)

                #  Lets get the best cost path out of cross over items
                if len(crossover_items) > 0:
                    best_crossover_item, path_f, path_b = get_best_crossover_item(graph, crossover_items,
                                                                                  frontier_start, explored_start,
                                                                                  explored_goal)
                    # #####print(best_crossover_item, path_f, path_b)
                    best_path = get_path_for_item(best_crossover_item, path_f, path_b)
                    return best_path
            else:
                #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                expand_frontier(graph, state_to_be_expanded, path_to_be_expanded, goal, frontier_start, explored_start,
                                heuristic)

        #  Backward search
        if not frontier_goal.is_queue_empty():

            (path_cost, path_to_be_expanded) = frontier_goal.pop()

            state_to_be_expanded = path_to_be_expanded[-1]
            explored_goal[state_to_be_expanded] = path_to_be_expanded

            if check_explored_states(state_to_be_expanded, explored_start):
                crossover_items = get_crossover_states(frontier_goal, explored_goal, explored_start)
                #  Lets get the best cost path out of cross over items
                if len(crossover_items) > 0:
                    best_crossover_item, path_b, path_f = get_best_crossover_item(graph, crossover_items,
                                                                                  frontier_goal, explored_goal,
                                                                                  explored_start)
                    best_path = get_path_for_item(best_crossover_item, path_f, path_b)
                    return best_path
            else:
                #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                expand_frontier(graph, state_to_be_expanded, path_to_be_expanded, start, frontier_goal, explored_goal,
                                heuristic)

    return []


def create_path(path_a, path_b, sorted_leg_costs):
    # #print(path_a, path_b)
    if not path_a and not path_b:
        return []
    if not path_a:
        return path_b

    if not path_b:
        return path_a

    path_a_set = set(path_a)
    path_b_set = set(path_b)

    if len(path_a_set) >= len(path_b_set):
        if path_b_set.issubset(path_a_set):
            return path_a
    elif len(path_b_set) >= len(path_a_set):
        if path_a_set.issubset(path_b_set):
            return path_b

    # common_element = list(path_a_set.intersection(path_b))[0]

    # nodes_a = leg_costs.keys()

    common_element = list((set(sorted_leg_costs[0]) & set(sorted_leg_costs[1])))[0]
    # ####print(common_element)

    # #####print("common element", common_element)
    # ####print(path_a)
    # ####print(path_b)

    #  Check if the common element is the last item
    if path_a.index(common_element) == len(path_a) - 1 or path_b.index(common_element) == len(path_b) - 1:
        #  Any of the last elements is our element

        if path_a.index(common_element) == len(path_a) - 1:
            path_1 = path_a
            path_2 = path_b
        else:
            path_1 = path_b
            path_2 = path_a

        # i know what path 1 is
        element_index = path_2.index(common_element)
        if element_index == 0:
            for i in range(1, len(path_2)):
                path_1.append(path_2[i])
        else:
            for i in range(len(path_2) - 2, -1, -1):
                path_1.append(path_2[i])
    else:
        # Case where both the lists have the element in first place
        path_a.reverse()
        for i in range(1, len(path_b)):
            path_a.append(path_b[i])

        path_1 = list(path_a)

    # ####print(path_1)
    return path_1


def create_path_element(path_a, path_b, common_element):
    # #print(path_a, path_b)
    if not path_a and not path_b:
        return []
    if not path_a:
        return path_b

    if not path_b:
        return path_a

    path_a_set = set(path_a)
    path_b_set = set(path_b)

    if len(path_a_set) >= len(path_b_set):
        if path_b_set.issubset(path_a_set):
            return path_a
    elif len(path_b_set) >= len(path_a_set):
        if path_a_set.issubset(path_b_set):
            return path_b

    #  Check if the common element is the last item
    if path_a.index(common_element) == len(path_a) - 1 or path_b.index(common_element) == len(path_b) - 1:
        #  Any of the last elements is our element

        if path_a.index(common_element) == len(path_a) - 1:
            path_1 = path_a
            path_2 = path_b
        else:
            path_1 = path_b
            path_2 = path_a

        # i know what path 1 is
        element_index = path_2.index(common_element)
        if element_index == 0:
            for i in range(1, len(path_2)):
                path_1.append(path_2[i])
        else:
            for i in range(len(path_2) - 2, -1, -1):
                path_1.append(path_2[i])
    else:
        # Case where both the lists have the element in first place
        path_a.reverse()
        for i in range(1, len(path_b)):
            path_a.append(path_b[i])

        path_1 = list(path_a)

    # ####print(path_1)
    return path_1


def get_best_crossover_item(graph, crossover_items, frontier_a, explored_a, explored_b):
    temp_cost = float('inf')

    for crossover_item in crossover_items:
        if frontier_a.__contains__(crossover_item):
            path_a = frontier_a.get_item(crossover_item)[1][-1]
        else:
            path_a = deepcopy(explored_a[crossover_item])

        path_b = deepcopy(explored_b[crossover_item])
        path_a_cost = get_path_cost(graph, path_a)  # Cost 1
        path_b_cost = get_path_cost(graph, path_b)  # Cost 2
        total_cost = path_a_cost + path_b_cost  # total cost of the path

        if total_cost < temp_cost:
            best_cost, item, best_path_a, best_path_b = total_cost, crossover_item, path_a, path_b
            temp_cost = total_cost

    # ####print(item, best_path_a, best_path_b)
    return item, best_path_a, best_path_b


def update_estimated_solution_costs(costs):
    est_leg_costs = costs['est_leg_costs']
    est_solution_costs = costs['est_solution_costs']
    for (leg1, leg2) in est_solution_costs.keys():
        est_solution_costs[(leg1, leg2)] = est_leg_costs[leg1] + est_leg_costs[leg2]

    # #####print(est_solution_costs)


def update_estimated_leg_costs(frontier_a, frontier_b, leg, costs):
    leg_costs = costs['leg_costs']
    est_leg_costs = costs['est_leg_costs']
    frontier_a_val = frontier_a.queue[0][0]
    frontier_b_val = frontier_b.queue[0][0]
    est_leg_costs[leg] = min(frontier_a_val, frontier_b_val, leg_costs[leg][0])
    # #####print(est_leg_costs)


from copy import deepcopy


def expand_frontier_tri(graph, common_dictionary, path_to_be_expanded, frontiers, frontier_node, costs):
    #  While expanding get the explored and search goals of the frontier node we are expanding
    state_to_be_expanded = path_to_be_expanded[-1]
    explored = common_dictionary[frontier_node]['explored']
    search_goals = common_dictionary[frontier_node]['search_goals']

    leg_costs = costs['leg_costs']
    frontier = frontiers[frontier_node]
    #  Add the state to be expanded to the explored
    explored[state_to_be_expanded] = path_to_be_expanded
    #  Expand the item from frontier
    # ####print("1:", path_to_be_expanded)

    path_of_state = deepcopy(path_to_be_expanded)

    neighbors = []
    # ####print("Neighbors of ", state_to_be_expanded, neighbors)

    for goal in search_goals:
        # heuristic_cost = new_path_cost + euclidean_dist_heuristic(graph, each_action, goal)
        # ####print("2: ", frontier_node, goal)
        other_goal = set(common_dictionary['goals']) - set([frontier_node, goal])
        # #print("Other goal", other_goal)
        explored_other_goal = common_dictionary[list(other_goal)[0]]['explored']

        explored_goal = common_dictionary[goal]['explored']
        leg = tuple(sorted((frontier_node, goal)))
        existing_leg_cost = leg_costs[leg][0]
        search_goals_goal = common_dictionary[goal]['search_goals']
        if state_to_be_expanded in explored_goal.keys():
            crossover_items = get_crossover_states(frontier, explored, explored_goal)

            # ####print("Cross over items :", crossover_items)

            #  Lets get the best cost path out of cross over items
            if len(crossover_items) > 0:
                best_crossover_item, path_f, path_b = get_best_crossover_item(graph, crossover_items,
                                                                              frontier, explored,
                                                                              explored_goal)
                # ####print(best_crossover_item, path_f, path_b)
                path_a = deepcopy(path_f)
                path_c = deepcopy(path_b)
                best_path = create_path_element(path_a, path_c, best_crossover_item)
                #  Add it to the legcosts
                # ####print(best_path)
                leg_path_cost = get_path_cost(graph, best_path)
                leg_costs[leg][0] = leg_path_cost
                leg_costs[leg][1] = best_path
                # ####print("Added leg:", best_path, leg_path_cost)
                search_goals.remove(goal)
                search_goals_goal.remove(frontier_node)

        else:
            if state_to_be_expanded in explored_other_goal.keys():
                # #print("found in explored of other goal", state_to_be_expanded, explored_other_goal)
                if get_path_cost(graph, path_to_be_expanded) < get_path_cost(graph,
                                                                             explored_other_goal[state_to_be_expanded]):

                    if existing_leg_cost > get_path_cost(graph, path_to_be_expanded):
                        if not neighbors:
                            neighbors = graph[state_to_be_expanded]
                            # print("Neighbors ", state_to_be_expanded, neighbors)
                        for each_action in neighbors:
                            # If that node is already explored
                            if each_action not in explored.keys():
                                # ####print("Bug")
                                # ####print(each_action)
                                # ####print("2:",path_of_state)
                                new_state_path = deepcopy(path_of_state)
                                new_state_path.append(each_action)
                                # ####print("3:", new_state_path)
                                # ####print(new_state_path)
                                new_path_cost = get_path_cost(graph, new_state_path)
                                if frontier.__contains__(each_action):
                                    priority, node = frontier.get_item(each_action)
                                    existing_path = node[-1]
                                    existing_cost = get_path_cost(graph, existing_path)
                                    # ####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                                    if new_path_cost < existing_cost:
                                        # new_state_path, new_path_cost = existing_path, existing_cost
                                        # ####print("1: ", new_state_path)
                                        frontier.remove(each_action)
                                        frontier.append((new_path_cost, frontier_node, goal, new_state_path))
                                else:
                                    frontier.append((new_path_cost, frontier_node, goal, new_state_path))

            else:
                if existing_leg_cost > get_path_cost(graph, path_to_be_expanded):
                    if not neighbors:
                        neighbors = graph[state_to_be_expanded]
                        # #print("Neighbors ", state_to_be_expanded, neighbors)
                    for each_action in neighbors:
                        # If that node is already explored
                        if each_action not in explored.keys():
                            # ####print("Bug")
                            # ####print(each_action)
                            # ####print("2:",path_of_state)
                            new_state_path = deepcopy(path_of_state)
                            new_state_path.append(each_action)
                            # ####print("3:", new_state_path)
                            # ####print(new_state_path)
                            new_path_cost = get_path_cost(graph, new_state_path)
                            if frontier.__contains__(each_action):
                                priority, node = frontier.get_item(each_action)
                                existing_path = node[-1]
                                existing_cost = get_path_cost(graph, existing_path)
                                # ####print("Existing cost", existing_cost, " New cost:", new_path_cost)
                                if new_path_cost < existing_cost:
                                    # new_state_path, new_path_cost = existing_path, existing_cost
                                    # ####print("1: ", new_state_path)
                                    frontier.remove(each_action)
                                    frontier.append((new_path_cost, frontier_node, goal, new_state_path))
                            else:
                                frontier.append((new_path_cost, frontier_node, goal, new_state_path))


def get_frontier(frontiers):
    temp_cost = float('inf')
    temp_frontier = PriorityQueue()
    for frontier in frontiers.values():
        # #####print(frontier)
        if not frontier.is_queue_empty():
            if len(frontier.queue) > 0:
                priority, count, node = frontier.queue[0]
                if priority < temp_cost:
                    temp_cost, temp_frontier = priority, frontier

    return temp_frontier


# def get_frontier(frontiers, sorted_scores):
#
#     initial_len = len(sorted_scores)
#     temp_cost = float('inf')
#     temp_frontier = PriorityQueue()
#
#     if initial_len > 0:
#         low_score = sorted_scores[0]
#         temp_frontier = frontiers[low_score]
#         sorted_scores.remove(low_score)
#     else:
#         for frontier in frontiers.values():
#             # #####print(frontier)
#             if not frontier.is_queue_empty():
#                 if len(frontier.queue) > 0:
#                     priority, count, node = frontier.queue[0]
#                     if priority < temp_cost:
#                         temp_cost, temp_frontier = priority, frontier
#
#     return temp_frontier


def calculate_best_solution(graph, leg_costs):
    sorted_legcosts = sorted(leg_costs, key=lambda k: leg_costs[k][0])
    if len(leg_costs) == 1:
        complete_path = leg_costs[sorted_legcosts[0]][1]
        complete_cost = get_path_cost(graph, complete_path)
    else:
        path_a = deepcopy(leg_costs[sorted_legcosts[0]][1])
        path_b = deepcopy(leg_costs[sorted_legcosts[1]][1])

        complete_path = create_path(path_a, path_b, sorted_legcosts)
        # #print(complete_path)

        complete_cost = get_path_cost(graph, complete_path)

    return complete_path, complete_cost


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

    if goals[0] == goals[1] == goals[2]:
        return []

    # Remove duplicates if any
    goals = list(set(goals))
    explored = {}  # Dictionary of dictionaries
    search_goals = {}
    search_goals_found = {}
    all_legs = []
    common_dictionary = {}
    leg_costs = {}
    frontiers = {}
    est_leg_costs = {}
    est_solution_costs = {}
    costs = {}

    # initialize explored and search goals
    for goal in goals:
        explored[goal] = {}
        frontiers[goal] = PriorityQueue()
        other_list = list(goals)
        other_list.remove(goal)
        search_goals[goal] = []
        search_goals_found[goal] = []
        for other_goal in other_list:
            search_goals[goal].append(other_goal)
            all_legs.append(tuple(sorted((goal, other_goal))))

    # Create legs and initialize with inf and empty path
    legs = list(set(all_legs))
    for leg in legs:
        leg_costs[leg] = [float('inf'), []]
        est_leg_costs[leg] = float('inf')

    costs['leg_costs'] = leg_costs
    costs['est_leg_costs'] = est_leg_costs
    rotated_legs = deque(legs)
    rotated_legs.rotate(1)
    # #####print(legs)
    # #####print(rotated_legs)
    # for i in range(len(legs)):
    #     est_solution_costs[tuple(sorted((legs[i], rotated_legs[i])))] = float('inf')

    # ####print(est_solution_costs)
    # costs['est_solution_costs'] = est_solution_costs

    rotated_goals = deque(goals)
    rotated_goals.rotate(1)
    # #####print(goals)
    # #####print(rotated_goals)
    for i in range(len(goals)):
        frontier = frontiers[goals[i]]
        frontier.append(
            (0, goals[i], rotated_goals[i], [goals[i]]))

    #  Add everything to a dictionary so it can be easily passed between methods
    for goal in goals:
        common_dictionary[goal] = {}
        common_dictionary[goal]['explored'] = explored[goal]
        common_dictionary[goal]['search_goals'] = search_goals[goal]
        common_dictionary[goal]['frontier'] = frontiers[goal]
        common_dictionary[goal]['search_goals_found'] = search_goals_found[goal]

    common_dictionary['goals'] = goals
    best_solution_cost = float('inf')
    best_solution_path = []
    n = 0
    search = True
    while search:
        # for frontier in frontiers.values():
        #     ###print(frontier.queue)
        #
        # for ex in explored.values():
        #     ###print(ex)

        common_frontier = get_frontier(frontiers)

        if not common_frontier.is_queue_empty():
            # #print("Frontier chosen:", common_frontier.queue)
            # #print("---------------------------")

            (path_cost, frontier_node, goal, path_to_be_expanded) = common_frontier.pop()
            leg = tuple(sorted((frontier_node, goal)))
            current_leg_cost = leg_costs[leg][0]

            count = 0

            leg_costs_list = list(leg_costs.values())
            for i in range(len(leg_costs)):
                if leg_costs_list[i][0] < float('inf'):
                    count = count + 1

            if len(leg_costs) - 1 == 0:
                expected_count = 1
            else:
                expected_count = len(leg_costs) - 1

            if count >= expected_count:
                temp_solution_path, temp_solution_cost = calculate_best_solution(graph, leg_costs)
                if temp_solution_cost < best_solution_cost:
                    best_solution_path, best_solution_cost = temp_solution_path, temp_solution_cost
                    # ####print("Yayyy Path found")
                    # ####print(best_solution_cost, best_solution_path)
                    # ####print("Return1")
                    # return best_solution_path

            if count == len(set(goals)):
                # ####print("return", best_solution_path)
                return best_solution_path
            search_goals_frontier = common_dictionary[frontier_node]['search_goals']
            if path_cost < best_solution_cost:
                if search_goals_frontier:
                    if len(search_goals_frontier) == 1 and count == 2:
                        # one leg found another not
                        sorted_legcosts = sorted(leg_costs, key=lambda k: leg_costs[k][0])
                        if best_solution_cost <= path_cost + leg_costs[sorted_legcosts[0]][0]:
                            return best_solution_path

                    expand_frontier_tri(graph, common_dictionary, path_to_be_expanded, frontiers, frontier_node,
                                        costs)
            else:
                search = False
                # #print("Leg costs:", leg_costs)
        else:
            search = False

    # #print(best_solution_path)
    return best_solution_path


def expand_frontier_tri_u(graph, common_dictionary, path_to_be_expanded, frontiers, frontier_node, costs,
                          complete_explored_counter, heuristic, landmarks_values):
    #  While expanding get the explored and search goals of the frontier node we are expanding
    state_to_be_expanded = path_to_be_expanded[-1]
    explored = common_dictionary[frontier_node]['explored']
    search_goals = common_dictionary[frontier_node]['search_goals']

    leg_costs = costs['leg_costs']
    frontier = frontiers[frontier_node]
    #  Add the state to be expanded to the explored

    explored[state_to_be_expanded] = path_to_be_expanded
    complete_explored_counter[state_to_be_expanded] = 1

    #  Expand the item from frontier
    # ####print("1:", path_to_be_expanded)

    path_of_state = deepcopy(path_to_be_expanded)
    path_dictionary = common_dictionary[frontier_node]['path_dictionary']

    neighbors = []
    ####print("Neighbors of ", state_to_be_expanded, neighbors)

    for goal in search_goals:
        # heuristic_cost = new_path_cost + euclidean_dist_heuristic(graph, each_action, goal)
        # ####print("2: ", frontier_node, goal)

        explored_goal = common_dictionary[goal]['explored']
        leg = tuple(sorted((frontier_node, goal)))
        existing_leg_cost = leg_costs[leg][0]
        search_goals_goal = common_dictionary[goal]['search_goals']
        frontier_goal = common_dictionary[goal]['frontier']
        other_goal = set(common_dictionary['goals']) - set([frontier_node, goal])
        # #print("Other goal", other_goal)
        explored_other_goal = common_dictionary[list(other_goal)[0]]['explored']

        # explored_union_frontier = list(explored_goal.keys()) + frontier_goal.get_items()

        if state_to_be_expanded in explored_goal.keys():
            crossover_items = get_crossover_states_new(frontier, explored, explored_goal, frontier_goal)
            frontier_goal = common_dictionary[goal]['frontier']
            #  Lets get the best cost path out of cross over items
            if len(crossover_items) > 0:
                best_crossover_item, path_f, path_b = get_best_crossover_item_new(graph, crossover_items,
                                                                                  frontier, explored,
                                                                                  explored_goal, frontier_goal,
                                                                                  frontier_node, goal,
                                                                                  common_dictionary)
                # #print(best_crossover_item, path_f, path_b)
                path_a = deepcopy(path_f)
                path_c = deepcopy(path_b)
                best_path = create_path_element(path_a, path_c, best_crossover_item)
                #  Add it to the legcosts
                # #print(best_path)
                leg_path_cost = get_path_cost(graph, best_path)
                if existing_leg_cost > leg_path_cost:
                    leg_costs[leg][0] = leg_path_cost
                    leg_costs[leg][1] = best_path
                    # print("Added leg:", best_path, leg_path_cost)
                    search_goals.remove(goal)
                    search_goals_goal.remove(frontier_node)
                    # print("updated search goals: ",search_goals, search_goals_goal)
        else:
            if state_to_be_expanded in explored_other_goal.keys():
                # #print("found in explored of other goal", state_to_be_expanded, explored_other_goal)
                if get_path_cost(graph, path_to_be_expanded) < get_path_cost(graph,
                                                                             explored_other_goal[state_to_be_expanded]):
                    # #print("Can be removed", state_to_be_expanded)
                    if existing_leg_cost > get_path_cost(graph, path_to_be_expanded):
                        if not neighbors:
                            neighbors = graph[state_to_be_expanded]
                            # #print("Frontier_node", frontier_node)
                            # #print("Neighbors of ", state_to_be_expanded, neighbors)
                            # #print("explored", explored)
                        for each_action in neighbors:
                            # If that node is already explored

                            if each_action not in explored.keys():
                                path_item = tuple(sorted((frontier_node, each_action)))
                                # ####print("Bug")
                                # ####print(each_action)
                                # ####print("2:",path_of_state)
                                new_state_path = deepcopy(path_of_state)
                                new_state_path.append(each_action)
                                # ####print("3:", new_state_path)
                                # ####print(new_state_path)
                                new_path_cost = get_path_cost(graph, new_state_path)
                                if path_item in path_dictionary.keys():
                                    existing_path, existing_cost = path_dictionary[path_item]
                                    # #print("Existing cost from path dictionary", existing_path, existing_cost, " New cost:", new_state_path, new_path_cost)
                                    if new_path_cost <= existing_cost:
                                        # print("New path found to ", each_action, " has less cost than the one in dictionary")
                                        # print("Removing the action ", each_action, " From existing frontier")
                                        # frontier.remove(each_action)
                                        frontier.append(
                                            (new_path_cost + landmarks_heuristic(graph, each_action, goal,
                                                                                 landmarks_values), frontier_node,
                                             goal, new_state_path))
                                        path_dictionary[path_item] = (new_state_path, new_path_cost)
                                        # print("Updated frontier 3", frontier.queue)
                                        # print("Updated dictionary 3", path_dictionary)
                                    # else:
                                    #     ###print("case where the item in frontier is better than the current item, so do not add the new one")
                                else:
                                    frontier.append(
                                        (
                                        new_path_cost + landmarks_heuristic(graph, each_action, goal, landmarks_values),
                                        frontier_node, goal,
                                        new_state_path))
                                    path_dictionary[path_item] = (new_state_path, new_path_cost)
                                    # print(path_item, new_state_path)
                                    # print("Updated frontier 4", frontier.queue)
                                    # print("Updated dictionary 4", path_dictionary)
            else:
                if existing_leg_cost > get_path_cost(graph, path_to_be_expanded):
                    if not neighbors:
                        neighbors = graph[state_to_be_expanded]
                        # print("Frontier_node", frontier_node)
                        # print("Neighbors of ", state_to_be_expanded, neighbors)
                        # print("explored", explored)
                    for each_action in neighbors:
                        # If that node is already explored

                        if each_action not in explored.keys():
                            path_item = tuple(sorted((frontier_node, each_action)))
                            # ####print("Bug")
                            # ####print(each_action)
                            # ####print("2:",path_of_state)
                            new_state_path = deepcopy(path_of_state)
                            new_state_path.append(each_action)
                            # ####print("3:", new_state_path)
                            # ####print(new_state_path)
                            new_path_cost = get_path_cost(graph, new_state_path)
                            if path_item in path_dictionary.keys():
                                existing_path, existing_cost = path_dictionary[path_item]
                                # #print("Existing cost from path dictionary", existing_path, existing_cost, " New cost:", new_state_path, new_path_cost)
                                if new_path_cost <= existing_cost:
                                    # #print("New path found to ", each_action, " has less cost than the one in dictionary")
                                    # ###print("Removing the action ", each_action, " From existing frontier")

                                    # frontier.remove(each_action)
                                    # print(landmarks_heuristic(graph, each_action, goal, landmarks_values))
                                    frontier.append((new_path_cost + landmarks_heuristic(graph, each_action, goal,
                                                                                         landmarks_values),
                                                     frontier_node,
                                                     goal, new_state_path))
                                    path_dictionary[path_item] = (new_state_path, new_path_cost)
                                    # #print("Updated frontier 1", frontier.queue)
                                    # print("Updated dictionary 1", path_dictionary)
                                # else:
                                #     ###print("case where the item in frontier is better than the current item, so do not add the new one")
                            else:
                                frontier.append(
                                    (new_path_cost + landmarks_heuristic(graph, each_action, goal, landmarks_values),
                                     frontier_node, goal,
                                     new_state_path))
                                path_dictionary[path_item] = (new_state_path, new_path_cost)
                                # print(path_item, new_state_path)
                                # print("Updated frontier 2", frontier.queue)
                                # print("Updated dictionary 2", path_dictionary)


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
    if goals[0] == goals[1] == goals[2]:
        return []

        # Remove duplicates if any
    goals = list(set(goals))
    explored = {}  # Dictionary of dictionaries
    search_goals = {}
    search_goals_found = {}
    all_legs = []
    common_dictionary = {}
    leg_costs = {}
    frontiers = {}
    est_leg_costs = {}
    costs = {}
    path_dictionary = {}
    complete_explored_counter = {}
    node_scores = {}

    # landmarks_values = compute_landmarks(graph)
    landmarks_values = landmarks
    # initialize explored and search goals
    for goal in goals:
        explored[goal] = {}
        frontiers[goal] = PriorityQueue()
        path_dictionary[goal] = {}
        other_list = list(goals)
        other_list.remove(goal)
        search_goals[goal] = []
        search_goals_found[goal] = []
        node_score = 0
        for other_goal in other_list:
            search_goals[goal].append(other_goal)
            all_legs.append(tuple(sorted((goal, other_goal))))
            node_score = node_score + heuristic(graph, goal, other_goal)
            # #print("node", goal,other_goal,  heuristic(graph, goal, other_goal))
        node_scores[goal] = node_score

    # #print(node_scores)
    # sorted_scores = sorted(node_scores, key=lambda k: node_scores[k])

    # Create legs and initialize with inf and empty path
    legs = list(set(all_legs))
    for leg in legs:
        leg_costs[leg] = [float('inf'), []]
        est_leg_costs[leg] = float('inf')

    costs['leg_costs'] = leg_costs
    costs['est_leg_costs'] = est_leg_costs
    rotated_legs = deque(legs)
    rotated_legs.rotate(1)
    rotated_goals = deque(goals)
    rotated_goals.rotate(1)

    for i in range(len(goals)):
        frontier = frontiers[goals[i]]
        # explored_goal = explored[goals[i]]
        # explored_goal[goals[i]] = [goals[i]]
        frontier.append((0, goals[i], rotated_goals[i], [goals[i]]))
        path_dictionary[goals[i]][tuple(sorted((goals[i], goals[i])))] = ([goals[i]], 0)

    #  Add everything to a dictionary so it can be easily passed between methods
    for goal in goals:
        common_dictionary[goal] = {}
        common_dictionary[goal]['explored'] = explored[goal]
        common_dictionary[goal]['search_goals'] = search_goals[goal]
        common_dictionary[goal]['frontier'] = frontiers[goal]
        common_dictionary[goal]['search_goals_found'] = search_goals_found[goal]
        common_dictionary[goal]['path_dictionary'] = path_dictionary[goal]

    common_dictionary['goals'] = goals

    best_solution_cost = float('inf')
    best_solution_path = []
    n = 0
    search = True
    while search:
        # for frontier in frontiers.values():
        #     print(frontier.queue)
        #
        # for ex in explored.values():
        #     print(ex)

        common_frontier = get_frontier(frontiers)

        if not common_frontier.is_queue_empty():
            # print("Frontier chosen:", common_frontier.queue)
            # print("---------------------------")

            (path_cost, frontier_node, goal, path_to_be_expanded) = common_frontier.pop()
            leg = tuple(sorted((frontier_node, goal)))
            path_item = tuple(sorted((frontier_node, path_to_be_expanded[-1])))
            current_leg_cost = leg_costs[leg][0]
            search_goals_frontier = common_dictionary[frontier_node]['search_goals']

            # #print("current node", frontier_node, "goal", goal)
            # #print("search goals", search_goals_frontier)
            # if goal in search_goals_frontier:
            # #print(path_dictionary)
            path_dictionary = common_dictionary[frontier_node]['path_dictionary']
            if path_item in path_dictionary.keys():
                # #print("path found in dictionary", path_item, path_dictionary[path_item][0])
                path_to_be_expanded = path_dictionary[path_item][0]

            count = 0

            leg_costs_list = list(leg_costs.values())
            for i in range(len(leg_costs)):
                if leg_costs_list[i][0] < float('inf'):
                    count = count + 1

            if len(leg_costs) - 1 == 0:
                expected_count = 1
            else:
                expected_count = len(leg_costs) - 1

            if count >= expected_count:
                temp_solution_path, temp_solution_cost = calculate_best_solution(graph, leg_costs)
                # #print("all legs", leg_costs)
                # #print("best cost, path",temp_solution_path, temp_solution_cost)
                if temp_solution_cost < best_solution_cost:
                    best_solution_path, best_solution_cost = temp_solution_path, temp_solution_cost
                    # print("solution: ",best_solution_path, best_solution_cost)
                    # print(search_goals)
                    # return best_solution_cost

            if count == len(set(goals)):
                return best_solution_path

            if goal in search_goals_frontier:
                current_node_heuristic = get_path_cost(graph, path_to_be_expanded) + \
                                         landmarks_heuristic(graph, path_to_be_expanded[-1], search_goals_frontier[0],
                                                             landmarks_values)
                if current_node_heuristic < best_solution_cost:
                    if search_goals_frontier:
                        if len(search_goals_frontier) == 1 and count == 2:
                            # one leg found another not
                            sorted_legcosts = sorted(leg_costs, key=lambda k: leg_costs[k][0])
                            # current_node_heuristic = get_path_cost(graph, path_to_be_expanded)
                            if best_solution_cost < leg_costs[sorted_legcosts[0]][0] + current_node_heuristic:
                                # print(frontier_node, path_to_be_expanded, leg_costs[sorted_legcosts[0]][0],
                                # current_node_heuristic)
                                # print("Return2:", best_solution_path)
                                # continue
                                return best_solution_path

                    expand_frontier_tri_u(graph, common_dictionary, path_to_be_expanded, frontiers, frontier_node,
                                          costs, complete_explored_counter, heuristic, landmarks_values)
                else:
                    search = False

            # print("Leg costs:", leg_costs)

        else:
            search = False

    # print("last return",best_solution_path, "search goals", search_goals)
    return best_solution_path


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
    keys = graph.nodes.keys()
    pairs = itertools.permutations(keys, 2)
    all_paths = {}

    for src, dst in pairs:
        # graph.reset_search()
        path = bidirectional_a_star(graph, src, dst, euclidean_dist_heuristic)
        path_cost = get_path_cost(graph, path)
        all_paths[tuple(sorted((src, dst)))] = (path, path_cost)
        # print(tuple(sorted((src, dst))),":", path,":",len(path),":", path_cost)

    #  choose 4 landmarks
    sorted_paths = sorted(all_paths, key=lambda k: all_paths[k][1])

    # get first 10 paths
    new_sorted_paths_sublist = sorted_paths[-20:len(sorted_paths)]
    # print(new_sorted_paths_sublist)
    res = [[i for i, j in new_sorted_paths_sublist],
           [j for i, j in new_sorted_paths_sublist]]
    new_list = list(set(res[0] + res[1]))

    # print(new_list)
    # # calculate distance
    # distance = {}
    # chosen_node = res[0][0]
    # new_list.remove(chosen_node)
    # print(chosen_node)
    # for each_node in new_list:
    #     distance[each_node] = all_paths[tuple(sorted((chosen_node, each_node)))][-1]
    #
    # print(distance.items())

    pairs = itertools.permutations(new_list, 4)
    # print(pairs)

    combination_sum = {}

    for item in pairs:
        distance = 0
        # print(item)
        four_pair = item
        for each_val in four_pair:
            first_element = each_val
            # print(first_element)
            for elem in four_pair:
                if elem == each_val:
                    distance = distance
                else:
                    distance = distance + all_paths[tuple(sorted((first_element, elem)))][1]

        combination_sum[item] = distance

    # print(combination_sum)

    sorted_pairs = sorted(combination_sum, key=lambda k: combination_sum[k])
    # print(sorted_pairs)

    # for pair in reversed(sorted_pairs):
    #     print(pair,":",combination_sum[pair])

    landmarks = list(sorted_pairs[-1])
    # print(landmarks)
    landmarks_values = []

    for each_landmark in landmarks:
        landmark_distance_dictionary = {}
        each_landmark_details = {}

        keys = graph.nodes.keys()
        for key in keys:
            #  Distance of the key from landmark
            if each_landmark == key:
                landmark_d = 0
            else:
                landmark_d = all_paths[tuple(sorted((each_landmark, key)))][-1]

            each_landmark_details[key] = landmark_d
        landmark_distance_dictionary[each_landmark] = each_landmark_details
        landmarks_values.append(landmark_distance_dictionary)

    # print(landmarks_values)

    return landmarks_values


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


def expand_frontier_tri_a(graph, common_dictionary, path_to_be_expanded, frontiers, frontier_node, costs,
                          complete_explored_counter, heuristic):
    #  While expanding get the explored and search goals of the frontier node we are expanding
    state_to_be_expanded = path_to_be_expanded[-1]
    explored = common_dictionary[frontier_node]['explored']
    search_goals = common_dictionary[frontier_node]['search_goals']

    leg_costs = costs['leg_costs']
    frontier = frontiers[frontier_node]
    #  Add the state to be expanded to the explored

    explored[state_to_be_expanded] = path_to_be_expanded
    complete_explored_counter[state_to_be_expanded] = 1

    #  Expand the item from frontier
    # ####print("1:", path_to_be_expanded)

    path_of_state = deepcopy(path_to_be_expanded)
    path_dictionary = common_dictionary[frontier_node]['path_dictionary']

    neighbors = []
    ####print("Neighbors of ", state_to_be_expanded, neighbors)

    for goal in search_goals:
        # heuristic_cost = new_path_cost + euclidean_dist_heuristic(graph, each_action, goal)
        # ####print("2: ", frontier_node, goal)

        explored_goal = common_dictionary[goal]['explored']
        leg = tuple(sorted((frontier_node, goal)))
        existing_leg_cost = leg_costs[leg][0]
        search_goals_goal = common_dictionary[goal]['search_goals']
        frontier_goal = common_dictionary[goal]['frontier']
        other_goal = set(common_dictionary['goals']) - set([frontier_node, goal])
        # #print("Other goal", other_goal)
        # explored_other_goal = common_dictionary[list(other_goal)[0]]['explored']

        # explored_union_frontier = list(explored_goal.keys()) + frontier_goal.get_items()

        if state_to_be_expanded in explored_goal.keys():
            crossover_items = get_crossover_states_new(frontier, explored, explored_goal, frontier_goal)
            frontier_goal = common_dictionary[goal]['frontier']
            #  Lets get the best cost path out of cross over items
            if len(crossover_items) > 0:
                best_crossover_item, path_f, path_b = get_best_crossover_item_new(graph, crossover_items,
                                                                                  frontier, explored,
                                                                                  explored_goal, frontier_goal,
                                                                                  frontier_node, goal,
                                                                                  common_dictionary)
                # #print(best_crossover_item, path_f, path_b)
                path_a = deepcopy(path_f)
                path_c = deepcopy(path_b)
                best_path = create_path_element(path_a, path_c, best_crossover_item)
                #  Add it to the legcosts
                # #print(best_path)
                leg_path_cost = get_path_cost(graph, best_path)
                if existing_leg_cost > leg_path_cost:
                    leg_costs[leg][0] = leg_path_cost
                    leg_costs[leg][1] = best_path
                    # print("Added leg:", best_path, leg_path_cost)
                    search_goals.remove(goal)
                    search_goals_goal.remove(frontier_node)
                    # print("updated search goals: ",search_goals, search_goals_goal)
        else:
            if existing_leg_cost > get_path_cost(graph, path_to_be_expanded):
                if not neighbors:
                    neighbors = graph[state_to_be_expanded]
                    # print("Frontier_node", frontier_node)
                    # print("Neighbors of ", state_to_be_expanded, neighbors)
                    # print("explored", explored)
                for each_action in neighbors:
                    # If that node is already explored

                    if each_action not in explored.keys():
                        path_item = tuple(sorted((frontier_node, each_action)))
                        # ####print("Bug")
                        # ####print(each_action)
                        # ####print("2:",path_of_state)
                        new_state_path = deepcopy(path_of_state)
                        new_state_path.append(each_action)
                        # ####print("3:", new_state_path)
                        # ####print(new_state_path)
                        new_path_cost = get_path_cost(graph, new_state_path)
                        if path_item in path_dictionary.keys():
                            existing_path, existing_cost = path_dictionary[path_item]
                            # #print("Existing cost from path dictionary", existing_path, existing_cost, " New cost:", new_state_path, new_path_cost)
                            if new_path_cost <= existing_cost:
                                # #print("New path found to ", each_action, " has less cost than the one in dictionary")
                                # ###print("Removing the action ", each_action, " From existing frontier")

                                # frontier.remove(each_action)
                                # print(landmarks_heuristic(graph, each_action, goal, landmarks_values))
                                frontier.append((new_path_cost + heuristic(graph, each_action, goal), frontier_node,
                                                 goal, new_state_path))
                                path_dictionary[path_item] = (new_state_path, new_path_cost)
                                # #print("Updated frontier 1", frontier.queue)
                                # print("Updated dictionary 1", path_dictionary)
                            # else:
                            #     ###print("case where the item in frontier is better than the current item, so do not add the new one")
                        else:
                            frontier.append(
                                (new_path_cost + heuristic(graph, each_action, goal), frontier_node, goal,
                                 new_state_path))
                            path_dictionary[path_item] = (new_state_path, new_path_cost)
                            # print(path_item, new_state_path)
                            # print("Updated frontier 2", frontier.queue)
                            # print("Updated dictionary 2", path_dictionary)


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

    # If start and goal are the same return empty list
    if start == goal:
        return []

    #  Setup initial values
    frontier_start, explored_start = PriorityQueue(), {}
    frontier_goal, explored_goal = PriorityQueue(), {}
    frontier_start.append((0, [start]))
    frontier_goal.append((0, [goal]))

    # Until both the frontiers are not empty
    while not frontier_start.is_queue_empty() or not frontier_goal.is_queue_empty():

        #  Forward search
        if not frontier_start.is_queue_empty():
            (path_cost, path_to_be_expanded) = frontier_start.pop()
            state_to_be_expanded = path_to_be_expanded[-1]
            explored_start[state_to_be_expanded] = path_to_be_expanded

            # ####print(frontier_start)

            if check_explored_states(state_to_be_expanded, explored_goal):
                crossover_items = get_crossover_states(frontier_start, explored_start, explored_goal)

                # #####print("Cross over items :", crossover_items)

                #  Lets get the best cost path out of cross over items
                if len(crossover_items) > 0:
                    best_crossover_item, path_f, path_b = get_best_crossover_item(graph, crossover_items,
                                                                                  frontier_start, explored_start,
                                                                                  explored_goal)
                    # #####print(best_crossover_item, path_f, path_b)
                    best_path = get_path_for_item(best_crossover_item, path_f, path_b)
                    return best_path
            else:
                #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                expand_frontier(graph, state_to_be_expanded, path_to_be_expanded, goal, frontier_start, explored_start,
                                haversine_dist_heuristic)

        #  Backward search
        if not frontier_goal.is_queue_empty():

            (path_cost, path_to_be_expanded) = frontier_goal.pop()

            state_to_be_expanded = path_to_be_expanded[-1]
            explored_goal[state_to_be_expanded] = path_to_be_expanded

            if check_explored_states(state_to_be_expanded, explored_start):
                crossover_items = get_crossover_states(frontier_goal, explored_goal, explored_start)
                #  Lets get the best cost path out of cross over items
                if len(crossover_items) > 0:
                    best_crossover_item, path_b, path_f = get_best_crossover_item(graph, crossover_items,
                                                                                  frontier_goal, explored_goal,
                                                                                  explored_start)
                    best_path = get_path_for_item(best_crossover_item, path_f, path_b)
                    return best_path
            else:
                #  nodes didn't intersect with the nodes from backward search just expand and add to frontier
                expand_frontier(graph, state_to_be_expanded, path_to_be_expanded, start, frontier_goal, explored_goal,
                                haversine_dist_heuristic)

    return []


def load_data(graph, time_left=None):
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
