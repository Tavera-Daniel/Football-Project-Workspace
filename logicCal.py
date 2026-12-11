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
    
    def GetRivalCeiling(self, TargetTeam, BoundaryRank):
        zoneSize = BoundaryRank - 1 # boundaryRank = first rank OUTSIDE the zone (2 = title, 5 = top 4, 18 = survival)

        rivals = [] #build a list of every OTHER team and their ceiling (max possible points)
        for team in self.standings:
            if team['team_name'] != TargetTeam['team_name']:
                ceiling = self.calculate_max_points(team['points'], team['played'])
                rivals.append({"team_name": team['team_name'], "ceiling": ceiling})

        #sort rivals by ceiling, highest first
        #key= tells sort WHAT to compare; reverse=True means biggest first
        rivals.sort(key=lambda rival: rival['ceiling'], reverse = True)

        gatekeeper = rivals[zoneSize - 1]
        #the gatekeeper is the rival in position zoneSize
        # (lists start at 0, so position 4 is index 3)
        
        return gatekeeper
        # e.g. {"team_name": "Brighton", "ceiling": 77}

    def CalculateMagicNumber(self, TargetTeam, gatekeeper, BoundaryRank):
        zoneSize = BoundaryRank - 1

        magicNumber = (gatekeeper['ceiling'] + 1) - TargetTeam['points']#to beat the gatekeepr's ceiling by at least 1 point

        pointsLeft = (38 - TargetTeam['played']) * 3 #how many points are stil possible to get
        targetMax = self.calculate_max_points(TargetTeam['points'], TargetTeam['played'])#what would the total points be if we get the pointsLeft

        
        #sorts other teams by their current points and calculates if its even possible to reach their current points (ex: 4th place team total)
        rivalPoints = []
        for team in self.standings:
            if team['team_name'] != TargetTeam['team_name']:
                rivalPoints.append(team['points'])
        rivalPoints.sort(reverse=True)
        pointsToCatch = rivalPoints[zoneSize - 1]

        if magicNumber <= 0:
            return {"magic_number": 0, "status": "CLINCHED"} #im already chilling
        elif targetMax < pointsToCatch:
            return {"magic_number": magicNumber, "status": "ELIMINATED"} #even winning all of them, im cooked
        elif magicNumber > pointsLeft:
            return {"magic_number": magicNumber, "status": "OUT_OF_CONTROL"} #I need to win all the games and hope they lose to have a chance
        else:
            return {"magic_number": magicNumber, "status": "ACTIVE"} # If I win, then i get it no matter what

        
        
    
        
        

        
        