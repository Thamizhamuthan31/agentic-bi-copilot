import sqlite3
import os

def create_mock_database():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(current_dir, '..', 'database', 'enterprise.db')
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Creating mock enterprise database schema...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS regional_sales (
            id INTEGER PRIMARY KEY,
            region TEXT,
            q3_revenue REAL,
            q4_revenue REAL,
            top_product TEXT
        )
    ''')
    
    # Insert mock data
    sales_data = [
        ('North', 450000, 520000, 'Cloud Infrastructure'),
        ('South', 320000, 310000, 'Cybersecurity Suite'),
        ('East', 580000, 610000, 'Data Analytics Platform'),
        ('West', 410000, 480000, 'Cloud Infrastructure')
    ]
    
    cursor.executemany('INSERT INTO regional_sales (region, q3_revenue, q4_revenue, top_product) VALUES (?, ?, ?, ?)', sales_data)
    conn.commit()
    conn.close()
    print(f"Database successfully provisioned at {db_path}")

if __name__ == "__main__":
    create_mock_database()