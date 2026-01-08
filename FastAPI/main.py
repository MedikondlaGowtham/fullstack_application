from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
import json
import pika
from fastapi.middleware.cors import CORSMiddleware

#creating an instance
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular default port
    allow_credentials=True,
    allow_methods=["*"],  # allows POST, GET etc.
    allow_headers=["*"],
)

# SQLite creating table
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)")
conn.commit()
conn.close()

class User(BaseModel):
    name: str
    age: int

# POST input to send message to RabbitMQ queue
@app.post("/user")
async def create_user(user: User):
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
        channel = connection.channel()
        channel.queue_declare(queue='user_queue', durable=True)
        channel.basic_publish(
            exchange='',
            routing_key='user_queue',
            body=json.dumps(user.dict()),
            properties=pika.BasicProperties(delivery_mode=2)  # make message persistent
        )
        connection.close()
        return {"message": "User data sent to queue"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send to queue: {e}")

# GET user details from DB
@app.get("/user")
def get_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return [{"id": u[0], "name": u[1], "age": u[2]} for u in users]
