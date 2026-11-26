import pandas as pd
import matplotlib.pyplot as plt
from database import get_connection

connection = get_connection()
df = pd.read_sql_query("SELECT * FROM products", connection)
connection.close()

df["scraped_at"] = pd.to_datetime(df["scraped_at"])

daily = df.groupby(df["scraped_at"].dt.date)["price"].mean()
print(daily)

daily.plot(title="Average price over time")
plt.show()