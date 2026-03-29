import psycopg2

def load_data(df):

    conn = psycopg2.connect(
    database="ETL_Project",
    user="postgres",
    password="YOUR_PASSWORD",
    host="127.0.0.1",
    port="5432"
)
    

    print("database connected successfully!")

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts(
        id INT PRIMARY KEY,
        user_id INT,
        title TEXT,
        body TEXT
    )
    """)

    for _, row in df.iterrows():
        cur.execute("""
        INSERT INTO posts(id, user_id, title, body)
        VALUES(%s,%s,%s,%s)
        ON CONFLICT (id) DO NOTHING
        """,
        (row['id'], row['user_id'], row['title'], row['body'])
        )

    conn.commit()

    cur.close()
    conn.close()

    print("Data loaded successfully!")