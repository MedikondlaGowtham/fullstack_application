import pika
import sqlite3
import json
import time

#inserts data into database in the name,age format
def save_to_db(user_data):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (user_data["name"], user_data["age"]))
    conn.commit()
    conn.close()

#rabbitmq acknowledges user details are received and saves data to user
def callback(ch, method, properties, body):
    user = json.loads(body)
    print(f" [x] Received {user}")
    try:
        save_to_db(user)
        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print(f"Failed to save to DB: {e}")

#default method to connect to rabbitmq
def start_consume():
    while True:
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
            channel = connection.channel()
            channel.queue_declare(queue='user_queue', durable=True)
            channel.basic_qos(prefetch_count=1)
            channel.basic_consume(queue='user_queue', on_message_callback=callback)
            print(" [*] Waiting for messages. To exit press CTRL+C")
            channel.start_consuming()
        except pika.exceptions.AMQPConnectionError:
            print(" [!] RabbitMQ not available. Retrying in 5 seconds...")
            time.sleep(5)

#starts the rabbitmq
if __name__ == "__main__":
    start_consume()
