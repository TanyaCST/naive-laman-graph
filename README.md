# CSC372 Final Project: Naive Laman Graph Recognision Algorithm

## Problem: Given an adjacency list of an undirected graph, determine whether this graph is a Laman Graph

**Input:** An adjacency list of an undirected graph (not a multigraph) in txt file

**Output:** True or False

The algorithm I am using is the **Naive/Brute force Algorithm** and in the final project, I am implementing it from stratch.

**Pseudocode**

* Check whether the graph has exactly 2n - 3 edges
    * If this condition is not satisfied, there is no need to iterate through the subgraphs. --> Return False.
* When the graph has exactly 2n - 3 edges, iterate through every subgraph has at least 2 verticies but no more than n vertices.
* For each distinct subgraph, check whether its number of edges is at most 2k - 3.
* If there exists a subgraph that has more than 2k - 3 edges, return False. This graph is not a Laman graph.
* Only when all subgraphs have at most 2k - 3 edges and the entire graph has exactly 2n - 3 edges, the algorithm returns True.

## How to run this program?

> **In short: in command line, run `python naive_laman.py` to go through my implementation of algorithm. No visualization here.**

> **To see the visualization, install streamlit with `pip install streamlit` and enter `streamlit run visualization.py`.**

This program includes 5 python files and 3 markdown files.
* Python files:
    1. `naive_laman.py`: contains a function 
    2. `visualization.py`: The file that contains code for visualization
        * To visualize this algorithm, you need to install `streamlit`. If you don't have `streamlit` installed, type in `pip install streamlit` in command line.
        * After installation, enter `streamlit run visualization.py` in command line. It will redirect you to a local visualzation in your default browser.
        * If you are having trouble visualizing, switch your python environment into python 3.9.6, which is the python environment I used for implementation.
    3. `visualize_user_manual.py`, `visualize_result.py`, `visualize_exploration.py`: Serves as the page to visualize the user manual, result and analysis, and exploration.
* Markdown files:
    * `user_manual.md`: the file that you are currently reading.
    * `result.md`: the file that contains the output of `naive_laman.py` and analysis about why is my implementation correct.
    * `exploration.md`: a file that includes the explorations I have done in terms of
        - Exploring theoretically optimal Laman Graph Verification algorithms using network flow.
            * Read 2 papers:
                1. *Forests, Frames, and Games: Algorithms for Matroid Sums and Applications* by Harold N. Gabow and Herbert H. Westermann
                2. *Towards an optimal algorithm for recognizing Laman graphs* by Ovidiu Daescu and Anastasia Kurdia
            * Summarize the algorithms they proposed based on my understanding and discuss why these algorithms are not used in real-life applications though they have more optimal complexity than the Pebble Game Algorithm.
