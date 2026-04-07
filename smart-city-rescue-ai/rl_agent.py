import random
import math

class RLAgent:
    """
    Agentic Reinforcement Learning Engine for Smart City Dispatch.
    Uses Q-Learning with Epsilon-Greedy strategy to optimize hospital/agency selection.
    """
    def __init__(self):
        # Q-table: (state_grid, agency_type, facility_name) -> learned_value
        self.q_table = {}
        self.alpha = 0.2  # Learning Rate
        self.gamma = 0.9  # Discount Factor
        self.epsilon = 0.15 # Exploration Rate
        
        # Grid discretization for Bhubaneswar
        self.grid_size = 0.05 # ~5km grid cells

    def _get_state(self, lat, lng):
        """Discretize continuous coordinates into grid cells."""
        grid_x = round(lat / self.grid_size)
        grid_y = round(lng / self.grid_size)
        return (grid_x, grid_y)

    def get_q(self, state, agency_type, facility_name):
        key = (state, agency_type, facility_name)
        return self.q_table.get(key, 0.0)

    def choose_action(self, lat, lng, agency_type, facilities):
        """
        Agentic selection of the best facility based on learned experience vs exploration.
        """
        if not facilities:
            return None

        state = self._get_state(lat, lng)

        # 1. Exploration (Chance to try new/underused facilities)
        if random.random() < self.epsilon:
            return random.choice(facilities)

        # 2. Exploitation (Choose facility with highest learned priority)
        # We combine learned Q-value with immediate distance heuristic
        def dispatch_priority(f):
            q_val = self.get_q(state, agency_type, f[1])
            dist = math.sqrt((lat - f[2])**2 + (lng - f[3])**2)
            # Higher Q and Lower Distance is better
            return q_val - (dist * 100) # Weighting distance as primary, Q as fine-tuner

        return max(facilities, key=dispatch_priority)

    def learn(self, lat, lng, agency_type, facility_name, distance, load_penalty, specialty_bonus):
        """
        Update the Q-table based on the success of a dispatch.
        """
        state = self._get_state(lat, lng)
        key = (state, agency_type, facility_name)
        
        # Reward Function: Low distance = high reward, specialty match = high reward
        # Penalty for high hospital load
        reward = (5.0 / (distance + 0.1)) + specialty_bonus - load_penalty
        
        old_q = self.q_table.get(key, 0.0)
        
        # standard Q-Update (SARSA-like for single-step selection)
        new_q = old_q + self.alpha * (reward - old_q)
        self.q_table[key] = new_q
        
        return reward