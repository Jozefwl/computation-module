from flask import Flask
import pika
import os
from pymongo import MongoClient
from dotenv import load_dotenv

debug = True

load_dotenv()

rabbitURL = os.getenv("RABBITMQ_URL")
queueName = os.getenv("QUEUE_NAME")

def connectToRabbit(connection):
    # should this be declared here?
    parameters = pika.URLParameters(rabbitURL)
    try:
        connection = pika.BlockingConnection(parameters)
        return connection
    except Exception as e:
        print("[ERROR] Could not connect to RabbitMQ.", e)
        return None

def getMessage(channel):
    try:
        method_frame, header_frame, body = channel.basic_get(queue=queueName)
        if(debug):
            print("[DEBUG] method_frame:", method_frame)
            print("[DEBUG] header_frame:", header_frame)
            print("[DEBUG] body:", body)
        return method_frame, header_frame, body
    except Exception as e:
        print("[ERROR] Error during getting message:", e)
        return None, None, None

if(debug):
    print("[DEBUG] Connstring:", rabbitURL)
    print("[DEBUG] Typeof Connstring:", type(rabbitURL))

connection = connectToRabbit(rabbitURL)

try:
    channel = connection.channel()
    if(channel.is_open):
        print("[INFO]: Channel connection established.")
        method_frame, header_frame, body = getMessage(channel)
except Exception as e:
    print("[ERROR] Could not open channel in RabbitMQ:", e)

