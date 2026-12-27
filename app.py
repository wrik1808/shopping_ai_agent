from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferMemory
from shoppinggpt.router.lib_semantic_router import (
    SemanticRouter,
    PRODUCT_ROUTE_NAME,
    CHITCHAT_ROUTE_NAME
)
from shoppinggpt.chain import create_chitchat_chain
from shoppinggpt.agent import ShoppingAgent

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Memory setup
SHARED_MEMORY = ConversationBufferMemory(return_messages=True)

# Initialize SemanticRouter
SEMANTIC_ROUTER = SemanticRouter()

app = Flask(__name__)


def get_llm():
    if not GOOGLE_API_KEY:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Copy .env.example to .env and add your Google AI API key."
        )
    return ChatGoogleGenerativeAI(
        temperature=0,
        model="gemini-1.5-flash",
        google_api_key=GOOGLE_API_KEY,
    )


def handle_query(query: str) -> dict:
    """Handle user query and return response."""
    llm = get_llm()
    guided_route = SEMANTIC_ROUTER.guide(query)
    
    if guided_route == CHITCHAT_ROUTE_NAME:
        chitchat_chain = create_chitchat_chain(llm, SHARED_MEMORY)
        response = chitchat_chain.invoke({"input": query})
    elif guided_route == PRODUCT_ROUTE_NAME:
        agent = ShoppingAgent(llm, SHARED_MEMORY)
        response = agent.invoke(query)
    else:
        response = "Unknown query type"
    
    # Get content from response
    content = (
        response.content if hasattr(response, 'content')
        else response['output'] if isinstance(response, dict) and 'output' in response
        else str(response)
    )
    
    # Update shared memory
    SHARED_MEMORY.chat_memory.add_user_message(query)
    SHARED_MEMORY.chat_memory.add_ai_message(content)
    
    return {
        'response': content,
        'type': guided_route
    }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['GET'])
def get_bot_response():
    user_message = request.args.get('msg')
    if not user_message or not user_message.strip():
        return jsonify({"error": "Provide a non-empty 'msg' query parameter."}), 400
    try:
        response = handle_query(user_message.strip())
    except RuntimeError as error:
        return jsonify({"error": str(error)}), 503
    print(f"User message: {user_message}")
    print(f"Bot response: {response}")
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1', port=5000)
