# Chat API

Real-time chat with rooms and message history.

## Stack
- Python 3
- Django 3.2+
- Django REST Framework
- Django Channels
- Daphne (ASGI)
- SQLite

## Features
- REST API for rooms and messages
- WebSocket real-time messaging
- Message history persistence
- Multiple clients in the same room

## Installation
```bash
git clone https://github.com/fivsky/chat-api.git
cd chat-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
daphne config.asgi:application  # или uvicorn config.asgi:application

