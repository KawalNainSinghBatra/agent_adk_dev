from flask import Flask, request, jsonify
from google.adk.agents.llm_agent import Agent

# --- Tool ---
def get_current_time(city: str) -> dict:
    return {"status": "success", "city": city, "time": "10:30 AM"}

# --- ADK Agent ---
root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="Tells the current time in a specified city.",
    instruction=(
        "You are a helpful assistant that tells the current time in cities. "
        "Use the 'get_current_time' tool for this purpose."
    ),
    tools=[get_current_time],
)

# --- HTTP Wrapper ---
app = Flask(__name__)

@app.route("/invoke", methods=["POST"])
def invoke_agent():
    user_input = request.json.get("query")
    response = root_agent.run(user_input)
    return jsonify(response)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
