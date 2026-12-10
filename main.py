#Main Logic Calculator
#This script is responsible for using the data from Data Fetcher and calculating the logic
#Use methods like calculate_top_4,identify_direct_rivals(), calculate_Title_hopes etc

from Data_Fetcher import Data_Fetcher
from logicCal import logicCal

fetch = Data_Fetcher()
league_table = fetch.FetchLeagueData(39) # Fetch the league data for Premier League (league_id = 39)

calculator = logicCal(league_table) # Create an instance of the Logic_Calculator with the fetched data
TTeam_stats = None
while TTeam_stats is None:
    targetTeam = input("Enter the name of your team: ") # Get user input for their team
    TTeam_stats = calculator.get_team_stats(targetTeam) # Get the stats for the target team


if TTeam_stats:
    maxPointsTeam = calculator.calculate_max_points(TTeam_stats['points'],TTeam_stats['played'])
    print(f"Found {TTeam_stats['team_name']} with {TTeam_stats['points']} points. It currently sits at {TTeam_stats['rank']}th place.")
    print(f"The highest amount of points {TTeam_stats['team_name']} can get are {maxPointsTeam} points")



barelyMadeTeam = calculator.barelyMadeIt()



print(f"The team in 1st place is: {league_table[0]['team_name']} ")






''' # --- LAYER 2: LOGIC ENGINE ---
METHOD GetRivalCeiling(AllTeams, TargetTeam, BoundaryRank):
    // Logic to find the max potential points of the "gatekeeper" team
    RETURN ceiling_value

METHOD CalculateMagicNumber(TargetPoints, RivalCeiling):
    // The (Ceiling - Points) + 1 math
    RETURN result

METHOD IdentifySixPointers(TargetTeam, UpcomingFixtures, RivalList):
    // Logic to see if upcoming games are against "Direct Rivals"
    RETURN match_list # '''