import numpy as np


class QLearn:
    def __init__(self, game, alpha=0.1, gamma=0.9, epsilon=0.1):
        self.game = game  # Game object
        self.Q = np.zeros((game.num_states, game.num_actions))  # Action-value function
        self.alpha = alpha  # Learning rate
        self.gamma = gamma  # Discount factor
        self.epsilon = epsilon  # Exploration rate

    def choose_action(self, state):
        """Choose an action according to the epsilon-greedy policy."""
        if np.random.random() < self.epsilon:
            # Choose a random action (exploration)
            action = np.random.randint(self.Q.shape[1])
        else:
            # Choose the action with the highest estimated value (exploitation)
            action = np.argmax(self.Q[state, :])
        return action

    def update(self, state, action, reward):
        """Update the action-value function using the Bellman equation."""
        next_state = self.game.next_state(state, action)  # Get the next state
        td_target = reward + self.gamma * np.max(self.Q[next_state, :])
        td_error = td_target - self.Q[state, action]
        self.Q[state, action] += self.alpha * td_error
