import sqlite3

def get_user_info_vulnerable(username):
    # Connect to a dummy database
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    # --- THE SECURITY ISSUE IS HERE ---
    # Using f-strings or string concatenation to build SQL queries allows
    # an attacker to manipulate the query structure.
    query = f"SELECT * FROM users WHERE username = '{username}'"
    
    print(f"Executing query: {query}") # For demonstration
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

# Example of how this breaks:
# If a user enters:  admin' OR '1'='1
# The query becomes: SELECT * FROM users WHERE username = 'admin' OR '1'='1'
# This returns ALL users, bypassing authentication.