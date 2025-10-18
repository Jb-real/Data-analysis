import pandas as pd


i = pd.read_csv("$tudents_scores.csv")

print("first 5 rows:")
print(i.head(),) 

print("column names:",i.columns.tolist())
print(f"Total rows: {i.shape[0]}, Total columns: {i.shape[1]}")  

print("Missing values per column:")
print(i.isnull().sum())  

i.fillna(i.mean(numeric_only=True),inplace=True)

i.to_csv("$tudents_scores_clean.csv", index=False)
 
                       #SECTION B: DATA ANALYSIS
print("Summary statistics:")
print(i.describe())  
print("EXPLANATIONS:")
print("-Mean: the average score of each subject")
print("-Std: standard deviation (i.e how spread out scores are:)")
print("-25%, 50%, 75%: percentiles showing score distribution") 

print("MEAN SCORE:")
print(i[["Math", "English", "Physics", "Chemistry", "Biology"]].mean())  

print("STANDARD DEVIATION:")
print(i[["Math", "English", "Physics", "Chemistry", "Biology"]].std())  

i["Total"] = i[["Math", "English", "Physics", "Chemistry", "Biology"]].sum(axis=1)

i["Average"] = i["Total"] / 5

print("Students with average score above 70:")
print(i[i["Average"] > 70][["Name", "Average"]]) 

sorted_data = i.sort_values(by="Average", ascending=False)
print("Data sorted by average (descending):")
print(sorted_data[["Name", "Average"]]) 

highest_score = i.loc[i["Total"].idxmax()]
lowest_score = i.loc[i["Total"].idxmin()]

print(f"Highest Total:{highest_score["Name"]}({highest_score["Total"]})")
print(f"Lowest Total:{lowest_score["Name"]}({lowest_score["Total"]})")