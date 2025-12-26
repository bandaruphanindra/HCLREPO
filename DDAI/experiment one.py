import random

class VacuumAgent:
    def __init__(self):
        self.location = random.choice(['A', 'B', 'C'])

    def sense(self, environment):
        return environment[self.location]

    def act(self, environment):
        if environment[self.location] == 'Dirty':
            print(f"Cleaning {self.location}")
            environment[self.location] = 'Clean'
        else:
            print(f"Moving to a random location")
            self.location = random.choice(['A', 'B', 'C'])

def main():
    locations = {'A': 'Dirty', 'B': 'Dirty', 'C': 'Dirty'}
    agent = VacuumAgent()

    for _ in range(10):  # Run the simulation for 10 steps
        print(f"Current location: {agent.location}, Status: {locations}")
        percept = agent.sense(locations)
        agent.act(locations)
        print(f"Percept: {percept}, Status after action: {locations}\n")

if __name__ == "__main__":
    main()
