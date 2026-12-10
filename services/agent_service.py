import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

# Foundry Configuration

endpoint =os.environ["endpoint"]
agent_name = os.environ["agent_name"]

# Validate environment variables

if not endpoint or not agent_name:
    raise ValueError(
        "Foundry project endpoint or agent name is missing."
    )



# Foundry Agent Service

def query_agent(user_message):

    with (
        DefaultAzureCredential() as credential,
        AIProjectClient(
            endpoint=endpoint,
            credential=credential,
            allow_preview=True,
        ) as project_client,
    ):

        # Connect to the existing Foundry agent

        openai_client = project_client.get_openai_client(
            agent_name=agent_name
        )

        # Create a conversation

        conversation = openai_client.conversations.create()

        # Send the user message to the agent

        response = openai_client.responses.create(
            conversation=conversation.id,
            input=[
                {
                    "role": "user",
                    "content": user_message
                }
            ],
        )

        # Return the agent response

        return {
            "agent": agent_name,
            "conversation_id": conversation.id,
            "response": response.output_text
        }