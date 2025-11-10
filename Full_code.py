def translate_dna_to_protein(dna_sequence):
    """
    Translates a DNA sequence into a protein string.
    
    DNA is read in groups of three called 'codons'. This function looks
    up each codon in a table to find the matching amino acid.
    """
    
    # A Python dictionary mapping all 64 DNA codons to their amino acid.
    # The '*' represents a 'STOP codon', which signals
    # that the protein sequence is finished.
    codon_table = {
        'ATA':'I', 'ATC':'I', 'ATT':'I', 'ATG':'M',
        'ACA':'T', 'ACC':'T', 'ACG':'T', 'ACT':'T',
        'AAC':'N', 'AAT':'N', 'AAA':'K', 'AAG':'K',
        'AGC':'S', 'AGT':'S', 'AGA':'R', 'AGG':'R',
        'CTA':'L', 'CTC':'L', 'CTG':'L', 'CTT':'L',
        'CCA':'P', 'CCC':'P', 'CCG':'P', 'CCT':'P',
        'CAC':'H', 'CAT':'H', 'CAA':'Q', 'CAG':'Q',
        'CGA':'R', 'CGC':'R', 'CGG':'R', 'CGT':'R',
        'GTA':'V', 'GTC':'V', 'GTG':'V', 'GTT':'V',
        'GCA':'A', 'GCC':'A', 'GCG':'A', 'GCT':'A',
        'GAC':'D', 'GAT':'D', 'GAA':'E', 'GAG':'E',
        'GGA':'G', 'GGC':'G', 'GGG':'G', 'GGT':'G',
        'TCA':'S', 'TCC':'S', 'TCG':'S', 'TCT':'S',
        'TTC':'F', 'TTT':'F', 'TTA':'L', 'TTG':'L',
        'TAC':'Y', 'TAT':'Y', 'TAA':'*', 'TAG':'*',
        'TGC':'C', 'TGT':'C', 'TGA':'*', 'TGG':'W',
    }

    # We will build the protein string by adding amino acids one by one
    protein = ""

    # Ensure the DNA sequence is uppercase to match the dictionary keys
    dna_sequence = dna_sequence.upper()

    # Loop through the DNA sequence, taking 3 characters (one codon) at a time.
    # range(start, stop, step)
    for i in range(0, len(dna_sequence), 3):
        
        # Get the 3-letter codon using string slicing
        codon = dna_sequence[i : i+3]

        # We must have a full 3-letter codon to translate
        if len(codon) == 3:
            
            # Look up the codon in our dictionary.
            # .get() is safer than brackets [] because if the codon (e.g., 'NNN')
            # isn't found, it will return '?' instead of crashing the program.
            amino_acid = codon_table.get(codon, '?')
            
            # If the amino acid is a STOP codon, we stop translating.
            if amino_acid == '*':
                break  # Exit the loop immediately
                
            # Add the new amino acid to our protein string
            protein += amino_acid

    return protein


def calculate_hamming_distance(str1, str2):
    """
    Calculates differences between two strings, padding them if lengths differ.
    """
    # 1. Find out which string is longer
    target_length = max(len(str1), len(str2))

    # 2. Pad the shorter strings with a filler character (e.g., '_')
    # ljust(width, fillchar) keeps the original text on the LEFT and adds padding to the RIGHT.
    str1_padded = str1.ljust(target_length, '_')
    str2_padded = str2.ljust(target_length, '_')

    print(f"Comparing: '{str1_padded}' vs '{str2_padded}'")

    distance = 0

    # 3. Loop through standard index numbers (0, 1, 2...) up to the target length
    for i in range(target_length):
        # Compare the characters at the same position index 'i'
        if str1_padded[i] != str2_padded[i]:
            distance += 1 # They are different, so increase the distance count

    return distance

# ==============================================
# Testing whether the functions work as expected
# ==============================================

# Test 1: DNA Translation
my_dna = input("Enter a DNA sequence: ").strip()
translated_protein = translate_dna_to_protein(my_dna)

print(f"Original DNA:  {my_dna}")
print(f"Translated Protein: {translated_protein}") 
print("-" * 20)

# Test 2: Hamming Distance between handles
slack_handle = input("Enter your Slack handle: ").strip()
twitter_handle = input("Enter your Twitter handle: ").strip()
dist = calculate_hamming_distance(slack_handle, twitter_handle)
print(f"Hamming distance between {slack_handle} and {twitter_handle}: {dist}")


#SURPRISE TASK:

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# --- Part A: Gene Expression Analysis ---
#
# 1. Load the differential expression results and normalized counts
deg_url = 'https://raw.githubusercontent.com/HackBio-Internship/2025_project_collection/refs/heads/main/Python/Dataset/hbr_uhr_deg_chr22_with_significance.csv'
counts_url = 'https://raw.githubusercontent.com/HackBio-Internship/2025_project_collection/refs/heads/main/Python/Dataset/hbr_uhr_top_deg_normalized_counts.csv'
df_deg = pd.read_csv(deg_url).set_index('name')
df_counts = pd.read_csv(counts_url, index_col=0)

#Clean up AND standardize the gene names in both files
df_deg.index = df_deg.index.str.strip().str.upper()
df_counts.index = df_counts.index.str.strip().str.upper()

# 4. Find the genes that are in BOTH dataframes
common_genes = df_deg.index.intersection(df_counts.index)

# 5. Filter BOTH dataframes to only keep the common genes
df_deg_common = df_deg.loc[common_genes]
df_counts_common = df_counts.loc[common_genes]

# --- Plot A: Clustered Heatmap ---
# 1. Find the "top differentially expressed genes" FROM THE COMMON LIST
#    (Remember to use 'PAdj' to match your file)
significant_genes_df = df_deg_common[
    (df_deg_common['PAdj'] < 0.05) & (np.abs(df_deg_common['log2FoldChange']) > 1)
]

# 2. Get the normalized counts for just those top genes
#    This will work now because we are only using genes we know are in both files
top_counts = df_counts_common.loc[significant_genes_df.index]

# 3. Create the clustered heatmap
sns.clustermap(
    top_counts,
    cmap="Blues",       # Use a blue color gradient as requested
    z_score=0,          # Scale rows (genes)
    figsize=(7, 7)
)
plt.suptitle('A: Clustered Heatmap of Top DEGs', y=1.02)


# --- Plot B: Volcano Plot ---
# We can still use the original df_deg for this plot,
# as it doesn't depend on the counts file.

# 1. Create the 'significance' column based on instructions
df_deg['significance'] = 'Not significant'
df_deg.loc[
    (df_deg['log2FoldChange'] > 1) & (df_deg['PAdj'] < 0.05), 'significance'
] = 'Upregulated'
df_deg.loc[
    (df_deg['log2FoldChange'] < -1) & (df_deg['PAdj'] < 0.05), 'significance'
] = 'Downregulated'

# 2. Create the color palette
palette = {
    'Upregulated': 'green',
    'Downregulated': 'orange',
    'Not significant': 'grey'
}

# 3. Plot log2FoldChange vs -log10(pADJ)
plt.figure(figsize=(7, 6))
sns.scatterplot(
    data=df_deg,
    x='log2FoldChange',
    y=-np.log10(df_deg['PAdj']), # Transform PAdj to -log10 scale
    hue='significance',
    palette=palette,
    s=15,
    edgecolor=None
)

# 4. Add dashed vertical lines at ±1
plt.axvline(x=1, color='grey', linestyle='--', lw=1)
plt.axvline(x=-1, color='grey', linestyle='--', lw=1)
plt.axhline(y=-np.log10(0.05), color='grey', linestyle='--', lw=1)

plt.title('B: Volcano Plot')
plt.xlabel('log2 Fold Change')
plt.ylabel('-log10 (Adjusted p-value)')



# --- Part B: Breast Cancer Data Exploration ---

# 1. Load the dataset 
cancer_url = "https://raw.githubusercontent.com/HackBio-Internship/2025_project_collection/refs/heads/main/Python/Dataset/data-3.csv"
df_cancer = pd.read_csv(cancer_url)

# --- Plot C: Scatter Plot (radius vs texture) ---
plt.figure(figsize=(6, 5))
sns.scatterplot(
    data=df_cancer,
    x='radius_mean',
    y='texture_mean',
    hue='diagnosis',
    s=20,
    alpha=0.7
)
plt.title('C: Scatter Plot (Radius vs Texture)')


# --- Plot D: Correlation Heatmap ---

# features to include in the heatmap
features_to_plot = [
    'radius_mean', 'texture_mean', 'perimeter_mean',
    'area_mean', 'smoothness_mean', 'compactness_mean'
]
# 1. Compute the correlation matrix for the six features
corr_matrix = df_cancer[features_to_plot].corr()

# 2. Plot as a heatmap with values annotated
plt.figure(figsize=(7, 6))
sns.heatmap(
    corr_matrix,
    annot=True,     # Show the correlation values
    fmt='.1f',      # Format values to one decimal place
    cmap='vlag'     # Use a blue-white-red colormap
)
plt.title('D: Correlation Heatmap')


# --- Plot E: Scatter Plot (smoothness vs compactness) ---
plt.figure(figsize=(6, 5))
sns.scatterplot(
    data=df_cancer,
    x='compactness_mean',
    y='smoothness_mean',
    hue='diagnosis',
    s=20,
    alpha=0.7
)
plt.grid(True) # Include gridlines as requested
plt.title('E: Scatter Plot (Smoothness vs Compactness)')


# --- Plot F: Density Plot (area distribution) ---
plt.figure(figsize=(6, 5))
sns.kdeplot(
    data=df_cancer,
    x='area_mean',
    hue='diagnosis',
    fill=True,         # Fill the area under the curve
    common_norm=False  # Normalize each curve independently
)
plt.title('F: Density Plot (Area Distribution)')

# --- Show all plots ---
plt.tight_layout()
plt.show() 