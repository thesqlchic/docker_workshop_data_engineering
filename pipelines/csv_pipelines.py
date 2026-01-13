import sys
import pandas as pd

#passing arguments from the terminal to python
print ('arguments', sys.argv)

#inserting a month into the month variable from the parameter
#the 1 in the square bracket indicates the value position that should be passed
month = int(sys.argv[1])

df = pd.DataFrame({"days": [1, 2], "number_of_passengers": [3, 4]})

#adding a new column to the dataframe called month
df['month'] = month

#reading the data frame to parquet

df.to_parquet(f"passengers_{month}.parquet", index=False)

print(df.head())
print(f"hello pipeline, month = {month}")

