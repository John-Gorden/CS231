#!/usr/local/bin/python3

"""
Write a program using SQLite and the database /users/abrick/resources/art.db,
 which contains a single table named art, to print out a chronological list of
 the civic artwork on the CCSF Ocean Campus.
"""

from typing import Generator
import sqlite3

def generate_artwork(matching_artworks)  -> Generator[str, None, None]:
    # Sort the matching artworks by creation_date in ascending order
    matching_artworks.sort(key=lambda x: x[0])

    for row in matching_artworks:
        creation_date, artist, facility = row[0], row[2], row[8]
        yield f"{creation_date}, {artist}, {facility}"

def main():
    connection = None  # Initialize connection variable outside of try block
    try:
        connection = sqlite3.connect("/users/abrick/resources/art.db")
        cursor = connection.cursor()

        # Step 1: Get the list of tables in the database
        tables_query = "SELECT name FROM sqlite_master WHERE type='table';"
        tables = cursor.execute(tables_query).fetchall()

        # Step 2: Display each table and its columns
        for table in tables:
            table_name = table[0]
            print(f"Table: {table_name}")

            # Get the columns for the current table
            columns_query = f"PRAGMA table_info({table_name});"
            columns = cursor.execute(columns_query).fetchall()

            # Display the column names
            column_names = [column[1] for column in columns]
            for column in columns:
                print(f" • {column[1]}")

        # Query to get all the data from the 'art' table
        query = "SELECT * FROM art;"

        artwork_results = cursor.execute(query).fetchall()

        matching_artworks = []
        for row in artwork_results:
            # Check if the search term is present in any field
            if any('CCSF Ocean Campus' in
                   str(field).replace('  ', ' ') for field in row):
                # Append the matching row to the list
                matching_artworks.append(row)

        print("\nChronological List of Artwork containing"
              " 'CCSF Ocean Campus':")
        for artwork in generate_artwork(matching_artworks):
            print(artwork)  # Print each artwork returned by the generator

    except Exception as e:
        print(f"An error occurred: {str(e)}")

    finally:
        # Close the connection only if it was opened successfully
        if connection is not None:
            connection.close()


if __name__ == '__main__':
    main()