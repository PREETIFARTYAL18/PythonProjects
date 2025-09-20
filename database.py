import mysql.connector

# Function to connect to the MySQL database
def connect_db():
    return mysql.connector.connect(
        host="localhost",  # Change if needed
        user="root",       # Your MySQL username
        password="password",  # Your MySQL password
        database="chat_app"  # The database we created
    )

# Function to save a message to the MySQL database
def save_message(username, message):
    conn = connect_db()
    cursor = conn.cursor()
    
    query = "INSERT INTO messages (username, message) VALUES (%s, %s)"
    cursor.execute(query, (username, message))
    
    conn.commit()
    conn.close()

# Function to retrieve message history from the MySQL database
def get_message_history():
    conn = connect_db()
    cursor = conn.cursor()
    
    query = "SELECT username, message, timestamp FROM messages ORDER BY timestamp ASC"
    cursor.execute(query)
    messages = cursor.fetchall()
    
    conn.close()
    return messages
