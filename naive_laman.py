import networkx as nx
from itertools import combinations
import time
import os

def check_laman_naive(adj_list):
    """ Check whether a given graph is a Laman Graph.
    : param adj_list: (dict[str: list[str]]) 
    :return : (bool) True if the graph is a Laman Graph. False if not.
    """
    # Create a simple undirected graph
    G = nx.read_adjlist(adj_list)

    # Store the nodes and edges of given graph into 2 separate lists
    nodes = G.nodes()
    edges = nx.to_edgelist(G)

    n = len(nodes) # n = the number of vertices in G
    m = len(edges) # m = the number of edges in G

    # Check condition: whether m is EXACTLY THE SAME as n
    if n < 2 or (m != 2*n -3):
        return False # This graph is NOT a Laman graph is this condition is not satisfied

    # Iterate through every possible subgraph with at least 2 vertices
    for k in range(2, n):
        # Use combinations() from itertools to go through every possible subset of k vertices in existing list of vertices
        for subset in combinations(nodes,k):
            
            # create a subgraph of G based on the subset of vertices and count the number of edges there
            e = G.subgraph(subset).number_of_edges()
            
            if e > (2*k-3):
                return False

    return True

def get_files(folder):
    """Create a list of string that contains all the file names in order
    : param folder_path: (string) the folder name
    :return : (list[str]) return a list of string in the format of (folder name)/(file name)
    """
    file = []
    
    # For every file inside this folder
    for f in os.listdir(folder):

        # if the file is a txt file
        if f.endswith('.txt'):
            # store its name in desired format (folder name)/(file name)
            file.append(f"{folder}/"+f)

    return sorted(file) # The list is sorted because once when I was testing the examples are not listed in order

def output(file_list):
    """ An output function
        Defined to avoid writing 2 exact same loop in main
    : param file_list: a list of graph.txt files
    """
    for f in file_list:
        print(f"File Path: {f}")
        
        G = nx.read_adjlist(f)
        n = nx.number_of_nodes(G)
        print(f"Number of nodes: {n}")
        obj = time.gmtime(0)

        is_laman = check_laman_naive(f)

        algo_time = time.time()

        print(f"Is this graph a Laman graph?  --{is_laman}")
        print(f"Time spent (s): {algo_time}")

        print(" ")

def main():
    examples = get_files("examples")
    counters = get_files("counter_examples")

    output(examples)
    output(counters)

if __name__ == "__main__":
    main()