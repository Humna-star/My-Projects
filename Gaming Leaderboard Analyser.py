import pandas as pd

#Part 1: Create a Pandas DataFrame with the given data
print("Part 1: Pandas Series")
scores = [67876449,67576449, 67876449, 67576449, 67876449, 67576449, 67876449, 67576449, 67876449]
players = pd.Series(scores, index=['Nightmare', 'Shadow', 'Phantom', 'Specter', 'Wraith', 'Reaper', 'Ghoul', 'Banshee', 'Poltergeist'])
print(players)

#Part 2: Create a DataFrame of gaming sets
print()
print('---- Part 2: Pandas DataFrame ----')
data = {
    'player': ['Nightmare', 'Shadow', 'Phantom', 'Specter', 'Wraith', 'Reaper', 'Ghoul', 'Banshee', 'Poltergeist'],
    'Level': [10, 20, 30, 40, 50, 60, 70, 80, 90],
    'Score': [67876449, 67576449, 67876449, 67576449, 67876449, 67576449, 67876449, 67576449, 67876449],
    'Wins': [5, 10, 15, 20, 25, 30, 35, 40, 45]
}
df = pd.DataFrame(data)
print(df)

#Part 3: Access row using .loc
print()
print('---- Part 3: Accessing rows ----')
print('Row 0 (top player):')
print(df.loc[0])
print()
print('Row 2 and 3:')
print(df.loc[2:3])

#Part 4: Load leaderboard.csv and view the data
print()
print('---- Part 4: Reading a CSV file ----')
full_df = pd.read_csv('leaderboard.csv')
print('First 5 rows (head):')
print(full_df.head())
print()
print('Last 3 rows (tail):')
print(full_df.tail(3))
print()
print('Dataset info:')
print(full_df.info())

#Part 5: Clean the data
print()
print('---- Part 5: Cleaning the data ----')
print('Rows with missing values removed (dropna):')
clean_df = full_df.dropna()
print(clean_df.to_string())
print()
print('Missing values filled with 0 (fillna):')
filled_df = full_df.fillna(0)
print(filled_df.to_string())
print()
print('Dataset description:')
print(full_df.describe())