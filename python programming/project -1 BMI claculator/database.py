import sqlite3

conn = sqlite3.connect("bmi.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bmi_records(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    weight REAL,
    height REAL,
    bmi REAL,
    category TEXT
)
""")

conn.commit()


def save_record(name, weight, height, bmi, category):
    cursor.execute("""
    INSERT INTO bmi_records(name, weight, height, bmi, category)
    VALUES(?,?,?,?,?)
    """, (name, weight, height, bmi, category))
    conn.commit()


def get_records():
    cursor.execute("""
    SELECT id,name,weight,height,bmi,category
    FROM bmi_records
    ORDER BY id DESC
    """)
    return cursor.fetchall()
def delete_record(record_id):
    cursor.execute(
        "DELETE FROM bmi_records WHERE id = ?",
        (record_id,)
    )
    conn.commit()
def get_bmi_values():
    cursor.execute("""
    SELECT id, bmi
    FROM bmi_records
    ORDER BY id
    """)
    return cursor.fetchall()
def update_record(record_id, name, weight, height, bmi, category):
    cursor.execute("""
    UPDATE bmi_records
    SET name=?, weight=?, height=?, bmi=?, category=?
    WHERE id=?
    """, (name, weight, height, bmi, category, record_id))
    conn.commit()