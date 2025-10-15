# **Project Report – Algorithm Quality Project: Map Project**

By Hugo Thollon and Naria Savary

## The Project

The goal is, using map data, to find the distance between two points on the map as well as a path connecting them. The objective is to find a path—preferably the shortest possible—while keeping in mind that the vastness of the datasets can make the task extremely time-consuming without careful consideration of the algorithm used to achieve this.

## Potential Problems

It is clear that when handling so many possibilities (a larger map exponentially increases the number of possible paths between two points), the execution time can become absurdly high without some prior thought about the algorithmic approach. Likewise, to remember and compare all possible paths, processing every option would require a phenomenal amount of memory.
However, when trying to solve these issues, one inevitably sacrifices some accuracy, introducing the risk that the result may not be optimal. Therefore, it’s essential to ensure that the solution doesn’t compromise result reliability beyond an acceptable level while achieving reasonable time and memory performance.

## Fixes and Adjustments

Since no pre-supplied algorithm was provided, we started with the suggested approach: **Dijkstra’s algorithm**, and then explored ways to improve the code while keeping the above considerations in mind.

Our first hypothesis was to start from Dijkstra’s base and make a **greedy version** of it. Thus, at each node, we look for the solution; if not found, we take the shortest available path. This is a very simplistic approach that comes with its share of problems, but we chose and implemented it to establish a foundation for this report.
Indeed, this solution significantly improves performance. However, we have no guarantee of finding the shortest path—in fact, it’s likely to find a much longer one. Moreover, the algorithm may easily end up blocked, unable to find a valid path even when one exists.

We then looked into implementing a currently used algorithm for this kind of task: **A\***, to obtain a performance and result comparison.

## Benchmark

For each benchmark, distances were rounded to 0.00001 km.

We did not include the detailed paths to keep the tables readable, but we indicate whether the paths differ.

### Serres 0: Saint-Pierre-de-Rivière to Saint-Pierre-de-Rivière

**Start:** node 469819297 – Saint-Pierre-de-Rivière
**End:** node 469819297 – Saint-Pierre-de-Rivière
**Straight-line distance:** 0 km

| Algorithm       | Duration | Distance found | Number of nodes\* |
| --------------- | -------- | -------------- | ----------------- |
| Dijkstra        | 0.000s   | 0 km           | 1                 |
| Greedy Dijkstra | 0.000s   | 0 km           | 1                 |
| A\*             | 0.001s   | 0 km           | 1                 |

\*The number of nodes traversed to reach the destination, including start and end nodes.

All three algorithms produced the same result.

### Serres 1: Saint-Pierre-de-Rivière to Las Prados

**Start:** node 469819297 – Saint-Pierre-de-Rivière
**End:** node 1792742726 – Las Prados
**Straight-line distance:** 0.42584 km

| Algorithm       | Duration | Distance found | Number of nodes\* |
| --------------- | -------- | -------------- | ----------------- |
| Dijkstra        | 1.754s   | 0.42833 km     | 6                 |
| Greedy Dijkstra | 0.041s   | 0.42833 km     | 6                 |
| A\*             | 0.266s   | 0.42833 km     | 6                 |

All three algorithms produced the same result.

### Serres 2: Saint-Pierre-de-Rivière to Cabane Coumauzil

**Start:** node 469819297 – Saint-Pierre-de-Rivière
**End:** node 1205464576 – Cabane Coumauzil
**Straight-line distance:** 4.51836 km

| Algorithm       | Duration | Distance found | Number of nodes\* |
| --------------- | -------- | -------------- | ----------------- |
| Dijkstra        | 53.444s  | 5.99709 km     | 27                |
| Greedy Dijkstra | 0.614s   | no path found  | N/A               |
| A\*             | 12.873s  | 5.99709 km     | 27                |

The greedy Dijkstra algorithm failed to find a solution.
Dijkstra and A\* produced the same result.

### Serres 3: Saint-Pierre-de-Rivière to Cautirac

**Start:** node 469819297 – Saint-Pierre-de-Rivière
**End:** node 1467560343 – Cautirac
**Straight-line distance:** 3.64983 km

| Algorithm       | Duration | Distance found | Number of nodes\* |
| --------------- | -------- | -------------- | ----------------- |
| Dijkstra        | 28.852s  | 4.03514 km     | 20                |
| Greedy Dijkstra | 0.647s   | no path found  | N/A               |
| A\*             | 4.293s   | 4.03514 km     | 20                |

The greedy Dijkstra algorithm failed to find a solution.
Dijkstra and A\* produced the same result.

### Serres 4: Cos to Cautirac

**Start:** node 1469646001 – Cos
**End:** node 1467560343 – Cautirac
**Straight-line distance:** 5.12747 km

| Algorithm       | Duration | Distance found | Number of nodes\* |
| --------------- | -------- | -------------- | ----------------- |
| Dijkstra        | 37.077s  | 6.38233 km     | 27                |
| Greedy Dijkstra | 0.647s   | no path found  | N/A               |
| A\*             | 4.293s   | 6.38233 km     | 27                |

The greedy Dijkstra algorithm failed to find a solution.
Dijkstra and A\* produced the same result.

### Ariège 1: Rochers de la Mirouge to Chanteraine

**Start:** node 27789470 – Rochers de la Mirouge
**End:** node 3961818121 – Chanteraine (in Ariège)
**Straight-line distance:** 45.24021 km

| Algorithm       | Duration            | Distance found | Number of nodes\* |
| --------------- | ------------------- | -------------- | ----------------- |
| Dijkstra        | over 9h             | ?? km          | ??                |
| Greedy Dijkstra | 5.717s              | no path found  | N/A               |
| A\*             | 21188.492s (=5.89h) | 56.31272 km    | 118               |

The greedy Dijkstra algorithm failed to find a solution.

A\* found a 56 km path. Google Maps suggests two options: 49.7 km and 57.2 km. Considering that OSM and Google Maps data differ slightly, the result is perfectly acceptable.

Dijkstra ran for over 9 hours without finding a solution—it was stopped manually. Had it continued, it might eventually have succeeded.

## Results and Observations

We observe that the **Greedy Dijkstra algorithm** only works for extremely simple cases. As soon as distances increase, it rarely finds a valid path because it never backtracks to previous nodes.

We also note that **A\*** is significantly faster than Dijkstra in every tested case.

These observations were expected, as A\* is an optimized version of Dijkstra and is the one most commonly used today in pathfinding algorithms.

However, it’s worth noting that in our case, the algorithms remain quite slow (6 hours for 56 km with A\*, over 9 hours for Dijkstra without completion). We acknowledge that our implementations could be vastly improved, notably by using more suitable data structures (e.g., `heapq`) and additional Python tools. Unfortunately, our time was too limited to learn and implement those optimizations.

### Additional Note

The nodes used in the Serres benchmark can also be used with the Ariège dataset, but computation times are much longer:

| Route (Saint-Pierre-de-Rivière → Cautirac) | data_serres | data_ariege            |
| ------------------------------------------ | ----------- | ---------------------- |
| A\*                                        | 4.293s      | 86.640s (=1.4 minutes) |
| Dijkstra                                   | 28.852s     | 994.921s (=16.5 min)   |

A\* found the same distance and number of nodes with both datasets, and Dijkstra did as well.

## Note on AI Usage

Most of this project was done manually.
The algorithms were entirely implemented by hand using online examples:

- French Wikipedia page on Dijkstra’s algorithm: [https://fr.wikipedia.org/wiki/Algorithme_de_Dijkstra](https://fr.wikipedia.org/wiki/Algorithme_de_Dijkstra)
- Online tutorial explaining A\*: [https://www.youtube.com/watch?v=6TsL96NAZCo](https://www.youtube.com/watch?v=6TsL96NAZCo)

AI was only used occasionally for minor Python syntax questions (e.g., how to retrieve a specific row in a pandas DataFrame). It also helped with a small heuristic optimization—suggesting storing computed results in a dictionary instead of recalculating them at each function call.
We emphasize that all logic behind the code was designed by us, and AI only contributed one micro-optimization and minor syntax help.

## Install and Use the Project

The project requires the Python dependencies `pandas` and `haversine`, which can be installed in a virtual environment using the following commands:

```bash
pip install pandas
pip install pandas-stubs
```

```bash
pip install haversine
```

To run the project, you will also need a dataset. You can download them from the [releases](#TODO).
In this report, we used the following files:

- `data_ariege/osm_nodes.csv`
- `data_ariege/osm_ways.csv.gz`
- `data_serres/osm_nodes.csv`
- `data_serres/osm_ways.csv`

Place the folder containing the data at the same level as the project files.
The data files can have either the `.csv` or `.csv.gz` extension.

In the `constants.py` file, update the relative paths for `NODES` and `WAYS` so they match your data.
You can then comment or uncomment the `STARTING_NODE_ID` and `DESTINATION_NODE_ID` constants depending on which nodes you want to use.

Finally, you can run the program with the following command:

```bash
python3 main.py
```
