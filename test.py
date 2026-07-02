from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

DB_URL = "postgresql://neondb_owner:npg_n3EwcrL2Agsf@ep-flat-hill-atshweeq-pooler.c-9.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


class Students(BaseModel):
    id: int
    name: str
    age: int


# Function to establish connection with the database
def get_connection_url():
    conn = psycopg2.connect(
        DB_URL,
        cursor_factory=RealDictCursor
    )
    return conn


# Save data to a text file
def save_data(data):
    with open("students.txt", "a") as f:
        f.write(f"{data.id},{data.name},{data.age}\n")


@app.post("/students")
def create_students(stud: Students):
    save_data(stud)
    return {"message": "Student data saved successfully"}


@app.post("/students/db/insert")
def store_student_in_db(student: Students):
    conn = get_connection_url()
    cursor = conn.cursor()

    insert_query = "INSERT INTO student (id, name, age) VALUES (%s, %s, %s)"
    cursor.execute(
        insert_query,
        (student.id, student.name, student.age)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Student inserted successfully into database"}