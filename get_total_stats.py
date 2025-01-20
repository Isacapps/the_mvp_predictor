from nba_api.stats.endpoints import LeagueLeaders
from nba_api.stats.library.parameters import SeasonType
import pandas as pd
from time import sleep
import datetime

def fetch_yearly_stats(start_year=2009, end_year=2025):
    """
    Fetch NBA player stats per year including ongoing season
    
    Args:
        start_year (int): Starting year
        end_year (int): Ending year (including ongoing season)
        
    Returns:
        pandas.DataFrame: Yearly stats with current season
    """
    yearly_stats = []
    current_year = datetime.datetime.now().year
    
    for year in range(start_year, end_year + 1):
        print(f"Fetching data for year {year}...")
        
        try:
            # Create season string (e.g., "2010-11")
            season = f"{year}-{str(year + 1)[-2:]}"
            
            # Fetch stats for the season
            stats = LeagueLeaders(
                season=season,
                season_type_all_star=SeasonType.regular,
                per_mode48='Totals'
            ).get_data_frames()[0]
            
            # Add year column (starting year of the season)
            stats['YEAR'] = year
            
            # Add season status flag
            stats['IS_COMPLETE_SEASON'] = year < current_year
            
            # Select and rename columns for clarity
            stats = stats[[
                'YEAR',
                'IS_COMPLETE_SEASON',
                'PLAYER',
                'TEAM',
                'GP',          # Games Played
                'MIN',         # Minutes
                'PTS',         # Points
                'AST',         # Assists
                'REB',         # Rebounds
                'STL',         # Steals
                'BLK',         # Blocks
                'FGM',         # Field Goals Made
                'FGA',         # Field Goals Attempted
                'FG_PCT',      # Field Goal Percentage
                'FG3M',        # 3-Pointers Made
                'FG3A',        # 3-Pointers Attempted
                'FG3_PCT',     # 3-Point Percentage
                'FTM',         # Free Throws Made
                'FTA',         # Free Throws Attempted
                'FT_PCT',      # Free Throw Percentage
                'TOV'          # Turnovers
            ]]
            
            yearly_stats.append(stats)
            
            # Sleep to avoid hitting API rate limits
            sleep(1)
            
        except Exception as e:
            print(f"Error fetching data for year {year}: {str(e)}")
            continue
    
    if yearly_stats:
        # Combine all years into a single DataFrame
        combined_stats = pd.concat(yearly_stats, ignore_index=True)
        
        # Sort by year and points (descending)
        combined_stats = combined_stats.sort_values(['YEAR', 'PTS'], ascending=[True, False])
        
        return combined_stats
    
    return None

def save_stats(stats, filename=None):
    """
    Save the yearly stats to a CSV file
    
    Args:
        stats (pandas.DataFrame): Statistics dataframe to save
        filename (str): Optional custom filename
    """
    if filename is None:
        current_date = datetime.datetime.now().strftime("%Y%m%d")
        filename = f"nba_yearly_stats_{current_date}.csv"
    
    stats.to_csv(filename, index=False)
    print(f"Stats saved to {filename}")

def main():
    # Fetch stats including current season
    stats = fetch_yearly_stats(2009, 2025)
    
    if stats is not None:
        # # Display basic summary
        # print("\nData Summary:")
        # print(f"Years covered: {stats['YEAR'].min()} to {stats['YEAR'].max()}")
        # print(f"Total player-seasons: {len(stats)}")
        # print(f"Unique players: {stats['PLAYER'].nunique()}")
        stats["YEAR"] = stats["YEAR"] + 1
        # Save to CSV
        save_stats(stats)
        
        # Display sample of the data
        print("\nSample of the yearly data:")
        print(stats.head())
        
        # Display current season leaders
        # current_season = stats[stats['YEAR'] == 2024]
        # if not current_season.empty:
        #     print("\nCurrent Season (2024-25) Top 5 Scorers:")
        #     print(current_season.head(5)[['PLAYER', 'TEAM', 'GP', 'PTS', 'AST']])
        
        # Display top scorer for each completed season
        # print("\nTop scorer for each season (including current season):")
        # top_scorers = stats.loc[stats.groupby('YEAR')['PTS'].idxmax()]
        # print(top_scorers[['YEAR', 'PLAYER', 'PTS', 'AST', 'GP', 'IS_COMPLETE_SEASON']].sort_values('YEAR'))
        
    else:
        print("No data was fetched. Please check your connection and try again.")

if __name__ == "__main__":
    main()