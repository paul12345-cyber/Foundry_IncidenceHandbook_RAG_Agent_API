from flask import Flask, request, jsonify
from azure.core.exceptions import ClientAuthenticationError
from services.agent_service import query_agent


app = Flask(__name__)


# Maximum request size
app.config["MAX_CONTENT_LENGTH"] = 1000 * 1000  # 1 MB


# Maximum user message length
MAX_MESSAGE_LENGTH = 9900

# Agent Chat Endpoint
@app.route("/api/chat", methods=["POST"])
def chat():

    # Check request content type
    if not request.is_json:
        return jsonify({
            "error": "Content-Type must be application/json"
        }), 415

    # Retrieve JSON request
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON request"
        }), 400

    # Retrieve user message
    user_message = data.get("message")

    # Validate user message
    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({
            "error": "A valid message is required"
        }), 400

    user_message = user_message.strip()

    # Validate message length
    if len(user_message) > MAX_MESSAGE_LENGTH:
        return jsonify({
            "error": "Message exceeds the maximum allowed length"
        }), 400

    try:

        # Send message to Foundry agent
        result = query_agent(user_message)

        # Return agent response

        return jsonify({
            "status": "success",
            "message": user_message,
            "agent": result["agent"],
            "conversation_id": result["conversation_id"],
            "response": result["response"]
        }), 200

    except ClientAuthenticationError:

        app.logger.exception("Foundry authentication failed")

        return jsonify({
            "status": "error",
            "error": "Backend authentication failed"
        }), 503

    except Exception:

        app.logger.exception("Agent request failed")

        return jsonify({
            "status": "error",
            "error": "Failed to process agent request"
        }), 500


# Request Size Error Handler
@app.errorhandler(413)
def request_too_large(error):

    return jsonify({
        "error": "Request exceeds the maximum allowed size"
    }), 413


# Run Flask Application

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )