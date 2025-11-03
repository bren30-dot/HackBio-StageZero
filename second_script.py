import pandas as pd

try:
    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv('team_data.csv')
    
    team_members = df.to_dict(orient='records')
except FileNotFoundError:
    print("The file 'team_data.csv' was not found.")
    print("Please ensure the file is in the same directory as this script.")
    team_members = [] # Initialize an empty list if file not found

except Exception as e:
    print(f"An error occurred: {e}")
    team_members = [] # Initialize an empty list if any other error occurs
 
print("\n")  
print("===Team Glycine===")
print("\n")

for member in team_members:
    print(f"Name: \t\t{member.get('name','NA')}")
    print(f"Slack: \t\t{member.get('slack_username', 'N/A')}")
    print(f"Country: \t{member.get('country', 'N/A')}")
    print(f"Hobby: \t\t{member.get('hobby', 'N/A')}")
    print(f"Affiliation: \t{member.get('affiliation', 'N/A')}")
    print(f"Favorite Gene: \t{member.get('favorite_gene', 'N/A')}")
    print("-" * 30) # Prints a separator line