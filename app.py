
import mysql.connector
from flask import Flask, render_template


app = Flask(__name__)

# Step 9: Create Function to Read Products
def get_products():

    # Step 10: Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="9848@Mysql",   # Replace with your MySQL password
        database="product"          # Your database name
    )

    # Step 11: Create Cursor
    cur = conn.cursor(dictionary=True)

    # Step 12: Execute SQL Query
    cur.execute("SELECT id, name, price FROM products")

    # Step 13: Fetch All Rows
    rows = cur.fetchall()

    # Step 14: Close Cursor and Connection
    cur.close()
    conn.close()

    # Step 15: Return the Data
    return rows

# Step 16: Create Home Route
@app.route("/")

def home():

    # Step 17: Send Data to HTML
    return render_template("index.html", products=get_products())

# Run the Flask Application
if __name__ == "__main__":
    app.run(debug=True)