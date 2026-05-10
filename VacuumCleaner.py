import random

class Environment(object):
    """Environment class with two locations A and B. 0 = Clean, 1 = Dirty."""
    def __init__(self):
        # Instantiate locations with default clean
        self.locationCondition = {'A': '0', 'B': '0'}
        
        # Randomize conditions: 0 (Clean) or 1 (Dirty)
        self.locationCondition['A'] = random.randint(0, 1)
        self.locationCondition['B'] = random.randint(0, 1)


class SimpleReflexVacuumAgent(Environment):
    """Simple reflex agent that cleans based on current location dirt status."""
    
    def __init__(self, Environment):
        # Display initial environment state
        print("Initial Environment State:", Environment.locationCondition)
        
        # Performance measurement score
        Score = 0
        
        # Randomly place vacuum at Location A (0) or B (1)
        vacuumLocation = random.randint(0, 1)
        
        # CASE 1: Vacuum starts at Location A
        if vacuumLocation == 0:
            print("\nVacuum is randomly placed at Location A.")
            
            # If Location A is Dirty
            if Environment.locationCondition['A'] == 1:
                print("Location A is Dirty. Cleaning now...")
                Environment.locationCondition['A'] = 0  # Clean A
                Score += 1  # +1 for cleaning
                print("Location A has been Cleaned. Score: +1")
                
                # Move to B
                print("Moving to Location B...")
                Score -= 1  # -1 for moving
                print("Score after move: -1")
                
                # If Location B is Dirty
                if Environment.locationCondition['B'] == 1:
                    print("Location B is Dirty. Cleaning now...")
                    Environment.locationCondition['B'] = 0  # Clean B
                    Score += 1
                    print("Location B has been Cleaned. Score: +1")
                else:
                    print("Location B was already Clean. No action needed.")
                    
            else:  # Location A is Clean
                print("Location A is already Clean.")
                print("Moving to Location B...")
                Score -= 1
                
                if Environment.locationCondition['B'] == 1:
                    print("Location B is Dirty. Cleaning now...")
                    Environment.locationCondition['B'] = 0
                    Score += 1
                    print("Location B has been Cleaned. Score: +1")
                else:
                    print("Location B is also Clean. Task complete.")
        
        # CASE 2: Vacuum starts at Location B
        elif vacuumLocation == 1:
            print("\nVacuum is randomly placed at Location B.")
            
            if Environment.locationCondition['B'] == 1:
                print("Location B is Dirty. Cleaning now...")
                Environment.locationCondition['B'] = 0
                Score += 1
                print("Location B has been Cleaned. Score: +1")
                
                print("Moving to Location A...")
                Score -= 1
                
                if Environment.locationCondition['A'] == 1:
                    print("Location A is Dirty. Cleaning now...")
                    Environment.locationCondition['A'] = 0
                    Score += 1
                    print("Location A has been Cleaned. Score: +1")
                else:
                    print("Location A was already Clean.")
                    
            else:  # Location B is Clean
                print("Location B is already Clean.")
                print("Moving to Location A...")
                Score -= 1
                
                if Environment.locationCondition['A'] == 1:
                    print("Location A is Dirty. Cleaning now...")
                    Environment.locationCondition['A'] = 0
                    Score += 1
                    print("Location A has been Cleaned. Score: +1")
                else:
                    print("Location A is also Clean. Task complete.")
        
        # Final output
        print("\nFinal Environment State:", Environment.locationCondition)
        print("Total Performance Measurement (Score):", Score)
        
        # Satisfaction message
        if Environment.locationCondition['A'] == 0 and Environment.locationCondition['B'] == 0:
            print("All locations are clean. Agent performed satisfactorily.")
        else:
            print("Some locations remain dirty. Agent may need improvement.")


# Run the agent
print("=== SIMPLE REFLEX VACUUM CLEANER AGENT ===\n")
theEnvironment = Environment()
theVacuum = SimpleReflexVacuumAgent(theEnvironment)
