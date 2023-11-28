import math
import random
import json

from datetime import datetime


def hashstate(state):
    return json.dumps(state, sort_keys=True)


class MCTS:
    def __init__(self, game, time_limit=None, iteration_limit=None):
        self.game = game
        self.time_limit = time_limit
        self.iteration_limit = iteration_limit
        self.roots = []

    def search(self, state):
        # self.roots[hashstate(state)] = root = Node(state)
        root = Node(state)
        self.roots.append(root)

        # if self.time_limit:
        #     time_limit = datetime.now() + self.time_limit
        # if self.iteration_limit:
        #     iteration_limit = self.iteration_limit

        # while True:
        for iteration in range(2000):
            node = root
            state = node.state

            # Select
            while not node.is_leaf():
                node = self.select(node)
                state = self.game.next_state(state, node.move)

            # Expand
            if not self.game.is_terminal(state):
                node = self.expand(node, state)
            else:
                self.backpropagate(node, self.game.utility(state))
                continue

            # Rollout
            rollout_result = self.rollout(state)
            self.backpropagate(node, rollout_result)

            # if self.time_limit and datetime.now() > time_limit:
            #     break
            # if self.iteration_limit and iteration_limit <= 0:
            #     break
            # if self.iteration_limit:
            #     iteration_limit -= 1
            #     # print(iteration_limit)

        return self.best_move(root)

    def select(self, node):
        """Select a child of node with the highest UCB1 score."""
        return max(node.children, key=lambda n: n.ucb1())

    def expand(self, node, state):
        """Expand node by adding a random child to it."""
        move = random.choice(self.game.valid_moves(state))
        next_state = self.game.next_state(state, move)
        child = Node(next_state, parent=node, move=move)
        node.children.append(child)
        return child

    def rollout(self, state):
        """Play a random game from the given state and return the result."""
        while not self.game.is_terminal(state):
            state = self.game.next_state(state, random.choice(self.game.valid_moves(state)))
        return self.game.utility(state)

    def backpropagate(self, node, result):
        """Propagate the result back up the tree to the root."""
        while node is not None:
            node.visits += 1
            node.results.append(result)
            node = node.parent

    def best_move(self, node):
        """Return the move that leads to the child with the highest win rate."""
        return max(node.children, key=lambda n: n.win_rate()).move


class Node:
    def __init__(self, state, parent=None, move=None):
        self.state = state
        self.parent = parent
        self.move = move
        self.children = []
        self.visits = 0
        self.results = []

    def is_leaf(self):
        """Return True if the node has no children, False otherwise."""
        return not self.children

    def ucb1(self):
        """Compute the UCB1 score for this node.

                UCB1 (Upper Confidence Bound 1) is a heuristic used in Monte Carlo Tree Search (MCTS) to balance exploration and
                exploitation. In MCTS, the goal is to find the best move by simulating random games from each possible move, and
                choosing the move that leads to the most wins.

                The UCB1 score for a node in the tree represents the expected value of that node, taking into account both the number
                of visits to the node and the uncertainty of its value. It is calculated as the average value of the node (the win rate)
                plus an exploration term that encourages the algorithm to visit nodes that have been visited less often.

                The exploration term is based on the number of visits to the parent node, as well as the number of visits to the current
                node. Nodes with a high number of visits have a lower exploration term, which means they are more likely to be selected.
                Nodes with a low number of visits have a higher exploration term, which means they are more likely to be explored. This
                helps the algorithm balance exploration and exploitation by ensuring that it continues to visit new nodes while also taking
                advantage of the information it has already gathered.

        Here is the formula for the UCB1 score:

        UCB1 = win_rate + exploration_factor

        exploration_factor = sqrt(2 * log(parent_visits) / current_node_visits)

        """

        if self.visits == 0:
            return float("inf")

        total_results = sum(self.results)
        win_rate = total_results / self.visits
        exploration_factor = math.sqrt(2 * math.log(self.parent.visits) / self.visits)
        return win_rate + exploration_factor

    def win_rate(self):
        """Compute the win rate for this node."""
        if self.visits == 0:
            return 0
        return sum(self.results) / self.visits


class Game:
    def __init__(self):
        # Set this to the initial state of the game
        self.initial_state = None

    def valid_moves(self, state):
        """Return a list of valid moves that can be made from the given state."""
        raise NotImplementedError

    def next_state(self, state, move):
        """Return the state that results from making the given move from the given state."""
        raise NotImplementedError

    def is_terminal(self, state):
        """Return True if the given state is a terminal state, False otherwise."""
        raise NotImplementedError

    def utility(self, state):
        """Return the utility value of the given terminal state."""
        raise NotImplementedError


# example Game class


class TicTacToe(Game):
    def valid_moves(self, state):
        """Return a list of valid moves that can be made from the given state."""
        valid_moves = []
        for i in range(3):
            for j in range(3):
                if state[i][j] == " ":
                    valid_moves.append((i, j))
        return valid_moves

    def next_state(self, state, move):
        """Return the state that results from making the given move from the given state."""
        i, j = move
        player = "X" if state[i][j] == "O" else "O"
        state[i][j] = player
        return state

    def is_terminal(self, state):
        """Return True if the given state is a terminal state, False otherwise."""
        for i in range(3):
            # Check rows
            if state[i][0] != " " and state[i][0] == state[i][1] == state[i][2]:
                return True
            # Check columns
            if state[0][i] != " " and state[0][i] == state[1][i] == state[2][i]:
                return True
        # Check diagonals
        if state[0][0] != " " and state[0][0] == state[1][1] == state[2][2]:
            return True
        if state[0][2] != " " and state[0][2] == state[1][1] == state[2][0]:
            return True
        # Check for draw
        for i in range(3):
            for j in range(3):
                if state[i][j] == " ":
                    return False
        return True

    def utility(self, state):
        """Return the utility value of the given terminal state."""
        for i in range(3):
            # Check rows
            if state[i][0] != " " and state[i][0] == state[i][1] == state[i][2]:
                return 1 if state[i][0] == "X" else -1
