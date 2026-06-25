# We want to extract data from a CSV using pandas
import duckdb
import pandas as pd

# Load csv from the same directory
df = pd.read_csv("Chocolate_Sales.csv")

# print(df)

result = duckdb.sql("""
            SELECT Country, SUM(Amount::BIGINT) AS total_amount
            FROM df
            GROUP BY Country
            ORDER BY total_amount DESC
                    """).df()

            # WHERE Country IN ('Australia', 'Japan', 'Germany', 'India')

print(result)

