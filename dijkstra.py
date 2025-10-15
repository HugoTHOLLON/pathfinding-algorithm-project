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


def get_next_node(dijkstra_dict: dict[int, NodeWeight], previous_node_id: int):
    """
    Search for the node with the smallest weight that has not been chosen already and return it's id.

    Parameters:

    dijkstra_dict -- dictionary of all the currently reachable nodes and their weight.

    previous_node_id -- the last chosen node. It is returned as default if no new smallest weight is found.
    """
    smallest_id = previous_node_id
    smallest_distance = math.inf

    for node_id, weight in dijkstra_dict.items():
        if not weight.already_chosen and weight.weight < smallest_distance:
            smallest_distance = weight.weight
            smallest_id = node_id

    dijkstra_dict[smallest_id].already_chosen = True
    return smallest_id


def dijkstra(start_id, destination_id, debug=False):
    """Executes the dijkstra algorithm"""

    # Setup the dictionary holding all nodes weight. Initialize it with the start node.
    dijkstra_dict: dict[int, NodeWeight] = {}
    dijkstra_dict[start_id] = NodeWeight(0, None, True)

    chosen_node_id = start_id

    # While there is a chosen node and it's not the end node, do
    while chosen_node_id and chosen_node_id != destination_id:
        # get the neighbors of the chosen node
        neighbors = get_neighbors_nodes(chosen_node_id)
        # for each neighbor, do
        for index, neighbor in neighbors.iterrows():
            # get the neighbor weight (if it was already registered)
            node_weight = dijkstra_dict.get(neighbor["node_id"])
            # set new distance made of the weight of the currently chosen node and it's distance with the neighbor
            new_distance = (
                neighbor["distance_km"] + dijkstra_dict.get(chosen_node_id).weight
            )  # dijkstra_dict.get(chosen_node_id).weight always returns something because chosen_node_id is always registered in the dict when using it

            # if the neighbor's weight isn't in the dict or if it's greater than the new distance, do
            if not node_weight or node_weight.weight > new_distance:
                # set a new NodeWeight for the neighbor
                dijkstra_dict[neighbor["node_id"]] = NodeWeight(
                    new_distance, chosen_node_id
                )
        # end of for each neighbor

        # select the next node (and mark it as already chosen)
        previous_chosen_node = chosen_node_id
        chosen_node_id = get_next_node(dijkstra_dict, chosen_node_id)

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
