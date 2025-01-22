import pandas as pd
from geopy.geocoders import Nominatim
import time
import random

# Liste des équipes NBA avec leurs stades et adresses
nba_teams = [
    {"Team": "Atlanta Hawks", "Stadium": "State Farm Arena", "Address": "1 State Farm Dr, Atlanta, GA 30303"},
    {"Team": "Boston Celtics", "Stadium": "TD Garden", "Address": "100 Legends Way, Boston, MA 02114"},
    {"Team": "Brooklyn Nets", "Stadium": "Barclays Center", "Address": "620 Atlantic Ave, Brooklyn, NY 11217"},
    {"Team": "Charlotte Hornets", "Stadium": "Spectrum Center", "Address": "333 E Trade St, Charlotte, NC 28202"},
    {"Team": "Chicago Bulls", "Stadium": "United Center", "Address": "1901 W Madison St, Chicago, IL 60612"},
    {"Team": "Cleveland Cavaliers", "Stadium": "Rocket Mortgage FieldHouse", "Address": "1 Center Ct, Cleveland, OH 44115"},
    {"Team": "Dallas Mavericks", "Stadium": "American Airlines Center", "Address": "2500 Victory Ave, Dallas, TX 75219"},
    {"Team": "Denver Nuggets", "Stadium": "Ball Arena", "Address": "1000 Chopper Cir, Denver, CO 80204"},
    {"Team": "Detroit Pistons", "Stadium": "Little Caesars Arena", "Address": "2645 Woodward Ave, Detroit, MI 48201"},
    {"Team": "Golden State Warriors", "Stadium": "Chase Center", "Address": "1 Warriors Way, San Francisco, CA 94158"},
    {"Team": "Houston Rockets", "Stadium": "Toyota Center", "Address": "1510 Polk St, Houston, TX 77002"},
    {"Team": "Indiana Pacers", "Stadium": "Gainbridge Fieldhouse", "Address": "125 S Pennsylvania St, Indianapolis, IN 46204"},
    {"Team": "Los Angeles Clippers", "Stadium": "Crypto.com Arena", "Address": "1111 S Figueroa St, Los Angeles, CA 90015"},
    {"Team": "Los Angeles Lakers", "Stadium": "Crypto.com Arena", "Address": "1111 S Figueroa St, Los Angeles, CA 90015"},
    {"Team": "Memphis Grizzlies", "Stadium": "FedExForum", "Address": "191 Beale St, Memphis, TN 38103"},
    {"Team": "Miami Heat", "Stadium": "FTX Arena", "Address": "601 Biscayne Blvd, Miami, FL 33132"},
    {"Team": "Milwaukee Bucks", "Stadium": "Fiserv Forum", "Address": "1111 Vel R. Phillips Ave, Milwaukee, WI 53203"},
    {"Team": "Minnesota Timberwolves", "Stadium": "Target Center", "Address": "600 First Ave N, Minneapolis, MN 55403"},
    {"Team": "New Orleans Pelicans", "Stadium": "Smoothie King Center", "Address": "1501 Dave Dixon Dr, New Orleans, LA 70113"},
    {"Team": "New York Knicks", "Stadium": "Madison Square Garden", "Address": "4 Pennsylvania Plaza, New York, NY 10001"},
    {"Team": "Oklahoma City Thunder", "Stadium": "Paycom Center", "Address": "100 W Reno Ave, Oklahoma City, OK 73102"},
    {"Team": "Orlando Magic", "Stadium": "Amway Center", "Address": "400 W Church St, Orlando, FL 32801"},
    {"Team": "Philadelphia 76ers", "Stadium": "Wells Fargo Center", "Address": "3601 S Broad St, Philadelphia, PA 19148"},
    {"Team": "Phoenix Suns", "Stadium": "Footprint Center", "Address": "201 E Jefferson St, Phoenix, AZ 85004"},
    {"Team": "Portland Trail Blazers", "Stadium": "Moda Center", "Address": "1 N Center Ct St, Portland, OR 97227"},
    {"Team": "Sacramento Kings", "Stadium": "Golden 1 Center", "Address": "500 David J Stern Walk, Sacramento, CA 95814"},
    {"Team": "San Antonio Spurs", "Stadium": "AT&T Center", "Address": "1 AT&T Center Parkway, San Antonio, TX 78219"},
    {"Team": "Toronto Raptors", "Stadium": "Scotiabank Arena", "Address": "40 Bay St, Toronto, ON M5J 2X2, Canada"},
    {"Team": "Utah Jazz", "Stadium": "Vivint Arena", "Address": "301 W South Temple, Salt Lake City, UT 84101"},
    {"Team": "Washington Wizards", "Stadium": "Capital One Arena", "Address": "601 F St NW, Washington, DC 20004"},
]

# Utiliser geopy pour obtenir les coordonnées géographiques
geolocator = Nominatim(user_agent="nba_stadium_locator")
for team in nba_teams:
    location = geolocator.geocode(team["Address"])
    if location:
        team["Latitude"] = location.latitude
        team["Longitude"] = location.longitude
    else:
        team["Latitude"] = None
        team["Longitude"] = None
    x = random.uniform(1,4)
    time.sleep(x)

# Créer un DataFrame
df = pd.DataFrame(nba_teams)

# Sauvegarder en CSV
output_path = "data/nba_logos/nba_teams_stadiums.csv"
df.to_csv(output_path, index=False)

print(f"CSV file with NBA teams and stadiums saved to {output_path}")
