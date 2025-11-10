# A list where each item is a dictionary representing a team member

team_members = [
    {
        "name": "Vishnushiri",
        "slack_username": "@vishnu shiri",
        "country": "India",
        "hobby": "Reading",
        "affiliation": "Bioinformatician",
        "favorite_gene": "SOD1"
    },   
    {
        "name": "Joy",
        "slack_username": "@Obiodan Joy",
        "country": "Nigeria",
        "hobby": "Exploring",
        "affiliation": "Statistician, ML Researcher",
        "favorite_gene": "NIL"
    },
    {
        "name": "JVictor",
        "slack_username": "@ONAH",
        "country": "Nigeria",
        "hobby": "Footballing",
        "affiliation": "Bioinformatician",
        "favorite_gene": "NIL"
    },
    {
        "name": "Aakash",
        "slack_username": "@Aakash Deva Thirukonda",
        "country": "Sweden",
        "hobby": "Cooking",
        "affiliation": "Bioinformatician",
        "favorite_gene": "TP53"
    },
    {
        "name": "Mary",
        "slack_username": "@Alo Yetunde Mary",
        "country": "Nigeria",
        "hobby": "Reading",
        "affiliation": "Bioinformatician",
        "favorite_gene": "DNMT3A"
    },
    {
        "name": "Opemidimeji ",
        "slack_username": "@Opemidimeji Osatoyinbo",
        "country": "Nigeria",
        "hobby": "Exploring; DIYs",
        "affiliation": "Researcher: Microbiologist; Molecular Biologist",
        "favorite_gene": "D86923"
    },
    {
        "name": "Amin",
        "slack_username": "@Amin",
        "country": "Malaysia",
        "hobby": "Reading",
        "affiliation": "Molecular biologist",
        "favorite_gene": "TERT"
    },
    {
        "name": "Oluwaseun",
        "slack_username": "@Oluwaseun Awosise",
        "country": "Nigeria",
        "hobby": "Watching Sitcoms",
        "affiliation": "Computational Biology",
        "favorite_gene": "BRCA1"
    },
    {
        "name": "Ishita",
        "slack_username": "@Ishita Chopra",
        "country": "India",
        "hobby": "Reading; Hiking",
        "affiliation": "Bioinformatician",
        "favorite_gene": "BCL2"
    },
    {
        "name": "Opeoluwa",
        "slack_username": "@Eadencre8ives",
        "country": "Nigeria",
        "hobby": "Troubleshooting & Movies",
        "affiliation": "Microbiology,Molecular Biology, Bioinformatics",
        "favorite_gene": "BRCA1"
    },
    {
        "name": "Olorunfemi",
        "slack_username": "@Femi",
        "country": "Nigeria",
        "hobby": "Watching Movies",
        "affiliation": "Cell Biology and Genetics, Bioinformatics",
        "favorite_gene": "Sonic Hedgehog"
    },
    {
        "name": "Brenda",
        "slack_username": "@Brenda Namugamba",
        "country": "Uganda",
        "hobby": "Sleeping; Eating",
        "affiliation": "Bioinformatician",
        "favorite_gene": "CFTR"
    }
]

# --- Script to print the information ---

print("=== Simple Python Script for Team Glycine ===")
print("\n") 

# Loop through each member in the list and print their details
for member in team_members:
    print(f"Name: \t\t{member.get('name', 'N/A')}")
    print(f"Slack: \t\t{member.get('slack_username', 'N/A')}")
    print(f"Country: \t{member.get('country', 'N/A')}")
    print(f"Hobby: \t\t{member.get('hobby', 'N/A')}")
    print(f"Affiliation: \t{member.get('affiliation', 'N/A')}")
    print(f"Favorite Gene: \t{member.get('favorite_gene', 'N/A')}")
    print("-" * 30) # Prints a separator line