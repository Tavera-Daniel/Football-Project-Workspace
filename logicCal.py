class logicCal:

    def __init__(self, standings_data):
        self.standings = standings_data

    def get_team_stats(self,team_name):
        for team in self.standings: #loops through the board looking for input
            if team['team_name'].lower() == team_name.lower():#makes it so case doesn't matter
                return team
        
        print("Are you sure you spelled your team right?")
        return None #returns nothing if the team isn't found
            
    def calculate_max_points(self, currentPoints,played):
        highestPoints = currentPoints + ((38 - played) * 3)
        return highestPoints
        
        
    
        
        

        
        