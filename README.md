# Cybersecurity RAG Agent REST API

A cybersecurity-focused Retrieval-Augmented Generation (RAG) agent developed using Microsoft Foundry and Foundry IQ and integrated into a Flask REST API to answer questions on cybersecurity incident response.

## Key Features

- AI agent development using Microsoft Foundry.
- Retrieval-Augmented Generation using Foundry IQ.
- Vector indexing and retrieval using Azure AI Search.
- Knowledge source integration using Azure Blob Storage.
- Microsoft Entra ID authentication.
- Flask REST API with JSON responses.
- Input validation and exception handling.

## System Architecture

Client Application → Flask REST API → Microsoft Foundry Agent → Foundry IQ → Azure AI Search → Cybersecurity Knowledge Base

## RAG Implementation

The search index was created using Azure AI Search by indexing and vectorising a cybersecurity incident response handbook stored in Azure Blob Storage, with appropriate role-based access control (RBAC) permissions configured for data access.

The search index was subsequently integrated into a Foundry IQ knowledge base and connected to the AI agent to provide contextually grounded responses.

## Installation and Configuration

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a template and configure the following environment variables:

```ini
FOUNDRY_PROJECT_ENDPOINT=YOUR_PROJECT_ENDPOINT
FOUNDRY_AGENT_NAME=YOUR_AGENT_NAME
```

Authenticate to Azure using Microsoft Entra ID through Azure CLI:

```bash
az login
```

## Running the Application

```bash
python app.py
```

The REST API runs locally at `http://127.0.0.1:5000`.

## API Testing Using cURL

The REST API can be tested by submitting cybersecurity-related questions to the agent using cURL in PowerShell.

```powershell
'{"message":"What is the incident evidence retention period?"}' | curl.exe -X POST http://127.0.0.1:5000/api/chat -H "Content-Type: application/json" --data-binary "@-"
```

The API returns a JSON response containing the agent's answer and conversation ID.
