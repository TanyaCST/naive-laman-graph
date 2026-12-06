## Results of `naive_laman.py`

```
File Path: examples/example_1.txt
Is this graph a Laman graph?  --True
Time spent (s): 1778190213.894845
 
File Path: examples/example_2.txt
Is this graph a Laman graph?  --True
Time spent (s): 1778190213.896011
 
File Path: examples/example_3.txt
Is this graph a Laman graph?  --True
Time spent (s): 1778190213.898369
 
File Path: examples/example_4.txt
Is this graph a Laman graph?  --True
Time spent (s): 1778190213.902863
 
File Path: examples/example_5.txt
Is this graph a Laman graph?  --True
Time spent (s): 1778190213.915871
 
File Path: counter_examples/counter_example_1.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.919863
 
File Path: counter_examples/counter_example_2.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.9202812
 
File Path: counter_examples/counter_example_3.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.9218829
 
File Path: counter_examples/counter_example_4.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.923573
 
File Path: counter_examples/counter_example_5.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.924028
 
File Path: counter_examples/counter_example_6.txt
Is this graph a Laman graph?  --False
Time spent (s): 1778190213.927807
```
## Analysis

To test my algorithm, I created 2 groups of graphs stored in 2 folders. The txt files in folder *examples* are Laman graphs stored as adjacency list. The txt files in folder *counter-examples* are not Laman graphs. 

All the outputs matches to their corresponding category. However, the exponential time complexity is not apparent based on the number of seconds listed about, especially for the examples 1 to 5. As the number of nodes in each distinct example increases by one, there is a subtle increase in the time computer spent on determining whether the given graph is an Laman graph or not, but the different is so subtle that is not distinguishable. The exponential complexity is better illustrated by the visualization in `visualization.py`. 

In the visualization, the number of subgraphs increases in an approximately exponential pattern as the number of nodes increases. The number of subgraphs for every example is listed below

```
Example#     Number of Nodes         Number of Subgraphs
example 1:          5                       24
example 2:          6                       55
example 3:          7                       118
example 4:          8                       245
example 5:          9                       500
```

Based on the "table" above, we can see that when the number of node increases by 1, the number of subgraphs for this graph approximately doubles, which matches to the $O(2^n)$ exponential complexity.