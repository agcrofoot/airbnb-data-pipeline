import pandas as pd
import pyodbc

# Connect to SQL Server
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=LAPTOP-28DVMCGA\\SQLEXPRESS;"
    "DATABASE=Airbnb;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()

# Load Excel sheets
excel_file = "C:/Users/birdc/source/repos/AirBnb/data/Airbnb_data.xlsx"

host_df = pd.read_excel(excel_file, sheet_name="Host")
neighborhood_df = pd.read_excel(excel_file, sheet_name="Neighborhood")
property_df = pd.read_excel(excel_file, sheet_name="Property")
transactions_df = pd.read_excel(excel_file, sheet_name="Transactions")

#Clean headers and remove duplicates
for df in [host_df, neighborhood_df, property_df, transactions_df]:
    df.columns = df.columns.str.strip()
    df.drop_duplicates(inplace=True)


#Insert data into Host table
for index, row in host_df.iterrows():
    cursor.execute("""
        INSERT INTO Host (host_id, host_name, host_since, accumulated_host_listing_count)
        VALUES (?, ?, ?, ?)
    """, row['host_id'], row['host_name'], row['host_since'], row['accumulated_host_listing_count'])

#Insert data into Neighborhood table
for index, row in neighborhood_df.iterrows():
    cursor.execute("""
        INSERT INTO Neighborhood (neighborhood, city, state, country, market)
        VALUES (?, ?, ?, ?, ?)
    """, row['neighborhood'], row['city'], row['state'], row['country'], row['market'])


# Convert nullable pandas types to native Python types for SQL Server
property_df = property_df.astype(object).where(pd.notnull(property_df), None)

#Insert data into Property table
for index, row in property_df.iterrows():
    cursor.execute("""
        INSERT INTO Property (
            id, property_description, address, zipcode, latitude, longitude, room_type,
            accommodates, bathrooms, bedrooms, beds, bed_type, square_feet,
            guests_included, availability_30, first_review, accumulated_number_of_reviews, last_review,
            host_id, neighborhood
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, row['id'], row['property_description'], row['address'], row['zipcode'],
         row['latitude'], row['longitude'], row['room_type'], row['accommodates'],
         row['bathrooms'], row['bedrooms'], row['beds'], row['bed_type'], row['square_feet'],
         row['guests_included'], row['availability_30'], row['first_review'], row['accumulated_number_of_reviews'], 
         row['last_review'], row['host_id'], row['neighborhood'])

#Insert data into Transactions table
for index, row in transactions_df.iterrows():
    cursor.execute("""
        INSERT INTO Transactions (
            transaction_date, id, price_per_night, extra_people_fee,
            nights_stayed, total_cost
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, row['transaction_date'], row['id'], row['price_per_night'], row['extra_people_fee'],
         row['nights_stayed'], row['total_cost'])

conn.commit()
conn.close()
print("All data successfully loaded into SQL Server!")

