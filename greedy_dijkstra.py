import pandas as pd
import math

from global_file import (
    NodeWeight,
    get_neighbors_nodes,
    # printArrayForDebug,
    getNodeName,
)

#########################################################################################
#########################################################################################
################################## Core methods #########################################
#########################################################################################
#########################################################################################


def get_next_node(
    neighbors: pd.DataFrame,
    previous_node_id,
    destination_id,
):
    """
    Search for the neighbor with the smallest distance that has not been chosen already and return it's id.
    If the destination is amongst the neighbors, returns it instead.

    Parameters:

    neighbors -- DataFrame containing all the non already chosen neighbors.

    previous_node_id -- the last chosen node. It is returned as default if no new smallest distance is found.

    destination_id -- the id of the searched node.
    """
    if previous_node_id == destination_id:
        return previous_node_id

    smallest_id = previous_node_id
    smallest_distance = math.inf

    # for each neighbor, do
    for index, neighbor in neighbors.iterrows():
        # get it's values
        id = neighbor["node_id"]
        distance = neighbor["distance_km"]
        # if this neighbor isn't the destination
        if id != destination_id:
            if smallest_distance > distance:
                smallest_id = id
                smallest_distance = distance
        else:  # if this neighbor is the destination return it to end the algorithm
            return id

    return smallest_id


def greedy_dijkstra(start_id, destination_id, debug=False):
    """
    Executes a greedy dijkstra algorithm. This algorithm searches for the neighbor node with
    the smallest distance instead of the smallest distance amongst all known distances.
    """

    # Setup the dictionary holding all nodes weight. Initialize it with the start node.
    dijkstra_dict: dict[int, NodeWeight] = {}
    dijkstra_dict[start_id] = NodeWeight(0, None, True)

    chosen_node_id = start_id

    # While there is a chosen node and it's not the end node, do
    while chosen_node_id and chosen_node_id != destination_id:
        # get the neighbors of the chosen node
        neighbors = get_neighbors_nodes(chosen_node_id)
        not_chosen_neighbors = neighbors.copy()
        # for each neighbor, do
        for index, neighbor in neighbors.iterrows():
            id = neighbor["node_id"]
            # get the neighbor weight (if it was already registered)
            node_weight = dijkstra_dict.get(id)
            # set new distance made of the weight of the currently chosen node and it's distance with the neighbor
            new_distance = (
                neighbor["distance_km"] + dijkstra_dict.get(chosen_node_id).weight
            )  # dijkstra_dict.get(chosen_node_id).weight always returns something because chosen_node_id is always registered in the dict when using it

            # if the neighbor's weight isn't in the dict or if it's greater than the new distance, do
            if not node_weight or node_weight.weight > new_distance:
                # set a new NodeWeight for the neighbor
                dijkstra_dict[id] = NodeWeight(new_distance, chosen_node_id)

            # if the neighbor was already chosen, do
            if dijkstra_dict[id].already_chosen:
                # remove it from this DataFrame
                not_chosen_neighbors = not_chosen_neighbors[
                    not_chosen_neighbors["node_id"] != id
                ]

        # end of for each neighbor

        # select the next node (and mark it as already chosen)
        previous_chosen_node = chosen_node_id
        chosen_node_id = get_next_node(
            not_chosen_neighbors, chosen_node_id, destination_id
        )
        dijkstra_dict[chosen_node_id].already_chosen = True

        if debug:
            # printArrayForDebug(dijkstra_dict)
            print(
                "\nChosen node: name: %s - distance: %f - parent name: %s"
                % (
                    getNodeName(chosen_node_id),
                    dijkstra_dict[chosen_node_id].weight,
                    getNodeName(dijkstra_dict[chosen_node_id].parent_node_id),
                )
            )

        if previous_chosen_node == chosen_node_id:
            return None
    # end of the algorithm, the shortest path has been found

    # format the returned data
    path = {
        "distance": dijkstra_dict[chosen_node_id].weight,
        "node_path": [chosen_node_id],
    }
    # get all parents using parent_node_id like a linked list starting with the last node.
    parent = dijkstra_dict[chosen_node_id].parent_node_id
    while parent:
        path["node_path"].append(parent)
        parent = dijkstra_dict[parent].parent_node_id
    # set the node path like: [start_node, node_1, ..., node_n, end_node]
    path["node_path"].reverse()

    return path
