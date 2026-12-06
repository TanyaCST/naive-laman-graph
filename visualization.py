import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from itertools import combinations
import os
from functools import partial

def visualize_laman(path):
    """ Uses the naive laman graph verification algorithm to visualize the process 
    : param path: (string) the name of txt file inside the folder
    """
    # Set the header of this visualization
    st.header("Naive Laman Graph Recognition Algorithm")

    # =============== Check whether the graph contains EXACTLY 2n-3 edges ================================
    # Set the subheader & Check the global condition
    st.subheader("Check whether the edges in the graph is EXACTLY 2n -3")

    # Read the graph
    Gn = nx.read_adjlist(path)

    # Preparing the visualization
    nodes = Gn.nodes()
    edges = Gn.edges()

    n = len(nodes)
    m = len(edges)

    threshold_n = 2 * n - 3
    is_valid_n = m == threshold_n

    fig, ax = plt.subplots()
    pos = nx.spring_layout(Gn, seed=36)

    # Draw base graph
    nx.draw(Gn, pos, with_labels=True, node_color='lightgrey', edge_color='lightgrey', ax = ax)

    # Highlight nodes and edges
    nx.draw_networkx_nodes(Gn, pos, nodelist=nodes, node_color='red' if not is_valid_n else 'green', ax = ax)
    nx.draw_networkx_edges(Gn, pos, edgelist=edges, edge_color='red' if not is_valid_n else 'green', width=2, ax = ax)

    st.pyplot(fig)

    st.write("### Checking entire graph")
    col1, col2, col3 = st.columns(3)
    col1.metric("Nodes", n)
    col2.metric("Edges", m)
    col3.metric("Threshold (2n-3)", threshold_n)

    # =============== Check whether the k-vertices graph contains AT MOST 2k-3 edges ================================
    if is_valid_n:
        st.success(f"Pass: {m} = {threshold_n}")

        st.subheader("Check whether the edges in the graph is AT MOST 2k -3")

        G = nx.read_adjlist(path)

        subgraphs = []
        pass_check = True # Keep track of whether there is any subgraph violating the condition already

        for i in range(2, n):
            if not pass_check: # If the condition is violated, no need to check other subgraph
                break
            
            # Use combinations() from itertools to go through every possible subset of k vertices in existing list of vertices
            for subset in combinations(nodes,i):
                subgraph = G.subgraph(subset)
                num_edges = subgraph.number_of_edges()
                
                subgraphs.append(subgraph)

                if num_edges > (2*i-3): # If the condition is violated, no need to check other subgraph
                    pass_check = False
                    break

        step = st.sidebar.slider("Subgraph", 0, len(subgraphs)-1, 0)
        current_subgraph = subgraphs[step]

        subgraph = G.subgraph(current_subgraph)

        k = len(subgraph.nodes())
        e = len(subgraph.edges())

        threshold = 2 * k - 3
        is_valid = e <= threshold

        fig, ax = plt.subplots()

        # Draw base graph
        nx.draw(G, pos, with_labels=True, node_color='lightgrey', edge_color='lightgrey', ax=ax)

        # Highlight current subset
        nx.draw_networkx_nodes(G, pos, nodelist=current_subgraph, node_color='red' if not is_valid else 'green', ax=ax)
        nx.draw_networkx_edges(G, pos, edgelist=subgraph.edges(), edge_color='red' if not is_valid else 'green', width=2, ax=ax)

        st.pyplot(fig)

        st.write(f"### Checking Subset: {current_subgraph}")
        col1, col2, col3 = st.columns(3)
        col1.metric("Nodes", k)
        col2.metric("Edges", e)
        col3.metric("Threshold (2k-3)", threshold)

        if is_valid:
            st.success(f"Pass: {e} <= {threshold}")
            
        else:
            st.error(f"FAIL: {e} > {threshold}")

    else:
        st.error(f"FAIL: {m} != {threshold_n}")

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

def generate_pages(file_list):
    """ Takes in a list of examples, run visualize_laman, and generate a list of pages
    : param file_list:
    :return :
    """
    pages = []

    for file in file_list:
        # Unique id is set up because there shouldn't be any overlapping url path
        unique_id = file.replace(".", "_").replace("/", "_")
        
        # Find the index of file name without folder name, / and .txt
        start_index = file.index('/') + 1
        end_index = file.index('.')

        # Filter the substring as the title
        title = file[start_index:end_index].replace("_", " ")

        # Create a new page
        page = st.Page(partial(visualize_laman, path=file), title=title, url_path=unique_id)

        pages.append(page)

    return pages

def main():
    # Get 2 lists of files (examples and counter examples)
    examples = get_files("examples")
    counters = get_files("counter_examples")

    # Set the navigator/side bar with other files
    navigator = {"User Manual" : [st.Page("pages/visualize_user_manual.py", title="User Manual", url_path="manual")],
                 "Result":[st.Page("pages/visualize_result.py", title="Result and Analysis", url_path="result")],
                 "Exploration":[st.Page("pages/visualize_exploration.py", title="Network-flow based Laman Verification", url_path="exploration")]}

    # Add examples and counter examples to the side bar
    if examples:
        navigator["Examples"] = generate_pages(examples)
    
    if counters:
        navigator["Counter Examples"] = generate_pages(counters)

    # Run the entire visualization
    pg = st.navigation(navigator)
    pg.run()

if __name__ == "__main__":
    main()