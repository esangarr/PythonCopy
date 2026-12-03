import pandas as pd

df = pd.read_csv('soccer.csv')

#------------------------------------------------------------------------------------------------------------------
# PART 1: DATA EXPLORATION

# 1. What is the "shape" of our dataset? How many rows and columns do we have?
print(df.shape)
# Answer 1: The shape is (10, 8), which means we have 10 rows and 8 columns.

# 2. Look at df.info(). Are all the variables numerical? What does Matches_Played represent?
df.info()
# Answer 2: No, not all variables are numerical. The "Team" column is of type 'object' (string)
# Matches_Played represents the total number of games played by each team.

# 3. According to df.describe(), who is the best team and the worst team in the league based on the average points?
print(df.describe())
# Answer 3: df.describe() shows that the maximum points is 22 and the minimum is 8. 
# By looking at the data, the best team is America (22 pts) and the worst is Puebla (8 pts).

# 4. Why do you think df.isnull().sum() is one of the most important commands in Data Science?
print(df.isnull().sum())
# Answer 4: It is crucial because it shows exactly how many missing values (NaN) exist in each column, 
# which is the necessary first step before cleaning the data or building models.

#------------------------------------------------------------------------------------------------------------------

#------------------------------------------------------------------------------------------------------------------
# PART 2: THE DATA CLEANING DILEMMA

# 5. If we run df.dropna(), what happens to our league?
df_dropped = df.dropna()
print(df_dropped.shape)
# Answer 5: We would lose half of the teams (5 rows deleted) because they have at least one missing value, reducing the league to only 5 teams.

# 6. Why would it be a BAD idea to use df.fillna(df.mean()) for this specific dataset?
# Demonstration code of what would happen (just for illustration):
# df_filled = df.fillna(df.mean(numeric_only=True))
# Answer 6: It would be a bad idea because it would give us illogical decimal numbers (e.g., 3.44 matches lost) 
# and it would break the real mathematical logic of soccer for each individual team.

# 7. What is the fundamental difference between dropping a row and imputing (filling) a value?
# Answer 7: Dropping deletes the entire row and you lose valuable information that was present in other columns. 
# Imputing (filling) replaces the empty space with a calculated value in order to save the rest of the row's data.

#------------------------------------------------------------------------------------------------------------------

#------------------------------------------------------------------------------------------------------------------
# PART 3: DOMAIN LOGIC & IMPUTATION (The Soccer Math)

# 8. Cruz Azul is missing the Lost column. If they played 10 matches, won 3, and drew 1, how do we mathematically find the missing value?
df.loc[df['Team'] == 'Cruz Azul', 'Lost'] = df['Matches_Played'] - df['Won'] - df['Drawn']
# Answer 8: Mathematically it is: Matches Lost = Played - Won - Drawn (10 - 3 - 1 = 6).

# 9. Santos is missing the Points column. What is the formula to calculate points in a soccer league?
df.loc[df['Team'] == 'Santos', 'Points'] = (df['Won'] * 3) + (df['Drawn'] * 1) + (df['Lost'] * 0)
# Answer 9: The formula is: (Matches Won * 3) + (Matches Drawn * 1). For Santos this results in 13 points.

# 10. Toluca is missing Matches_Played. Without guessing, how do we know how many games they played?
df.loc[df['Team'] == 'Toluca', 'Matches_Played'] = df['Won'] + df['Drawn'] + df['Lost']
# Answer 10: By summing the results of their matches: Won + Drawn + Lost (5 + 2 + 3 = 10 matches).

# 11. Chivas is missing Goals_For (Goals scored). Is there a mathematical formula to deduce this from the other columns?
# Answer 11: No, there is no formula to deduce goals scored based solely on matches won/lost and points. Goals are independent events and we would need another metric like Goal Difference.

# Display the final dataset with the calculated values
print(df)
#------------------------------------------------------------------------------------------------------------------