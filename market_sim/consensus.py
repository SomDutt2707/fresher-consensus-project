
# Simple Majority Consensus Simulation
# Author: Som Dutt Sharma
# Level: B.Tech Fresher (Beginner Friendly)
# No external libraries used

class Node:
    def __init__(self, node_id):
        self.node_id = node_id

    def vote(self, value):
        # Each node votes for the received value
        return value


def majority_consensus(nodes, proposal):
    votes = []

    # Collect votes from all nodes
    for node in nodes:
        vote = node.vote(proposal)
        votes.append(vote)

    # Count votes manually using dictionary
    vote_count = {}
    for v in votes:
        if v in vote_count:
            vote_count[v] = vote_count[v] + 1
        else:
            vote_count[v] = 1

    # Find value with maximum votes
    winner = None
    max_votes = 0

    for key in vote_count:
        if vote_count[key] > max_votes:
            max_votes = vote_count[key]
            winner = key

    return winner


def main():
    # Create nodes
    nodes = []
    for i in range(5):
        nodes.append(Node(i))

    # Proposed value
    proposal = 100

    # Find consensus
    result = majority_consensus(nodes, proposal)

    print("Proposed Value:", proposal)
    print("Consensus Result:", result)


if __name__ == "__main__":
    main()
