# Dialogflow Webhook with Python (uv)

This project shows how to build a **Python webhook backend** using [uv](https://github.com/astral-sh/uv) that integrates with **Google Dialogflow**.  
When a user enters a prompt in Dialogflow, the system identifies the **intent** and sends it to the local webhook. The webhook processes the request and sends back a response.

---

## 🚀 Project Overview
- Python project setup using **uv**
- REST API server with **Flask**
- Google Dialogflow detects **intent** from user query
- Local webhook handles the intent and returns a response
- **ngrok** is used to expose local server for Dialogflow testing

---

## Configure Dialogflow

- Open Dialogflow Console
- Create or select an agent.
- Create intents (e.g., GreetingIntent, HelpIntent).
- Go to Fulfillment → Enable Webhook → Paste your ngrok URL:

- https://<your-ngrok-id>.ngrok.io/webhook


---

## 🔧 Setup Steps

### 1. Install uv
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version


uv add flask
uv add uvicorn
uv run main.py

