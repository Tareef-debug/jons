import numpy as np
import pandas as pd
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)

tables = pd.read_sql(""" SELECT * FROM sqlite_master WHERE type = 'table'""",conn)

tables

joined_city = pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name FROM country c INNER JOIN city ci ON c.Country_Id == ci.Country_Id""",conn)

joined_city

joined_left = pd.read_sql("""SELECT * FROM player LEFT JOIN season ON player.Player_Id == season.Man_of_the_series""",conn)

joined_cross = pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name FROM country c CROSS JOIN city ci""",conn)

joined_cross

union = pd.read_sql("""SELECT Player_Name FROM Player UNION SELECT Team_Name FROM team""",conn)

union

print(tables)
print(joined_city)
print(joined_left)
print(joined_cross)
print(union)