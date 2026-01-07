import sys
import os

# add project root folder to python path
current_folder = os.path.dirname(__file__)
project_folder = os.path.abspath(os.path.join(current_folder,".."))
sys.path.append(project_folder)

from market_sim.consensus import Node, majority_consensus

def run_test():
    nodes = [Node(1), Node(2), Node(3)]
    result = majority_consensus(nodes, 50)

    if result == 50:
        print("TEST PASSED")
    else:
        print("TEST FAILED")

if __name__ == "__main__":
    run_test()
