from services.analytics_service import check_model_drift
from services.api_service import get_fx_rate
from services.retrieve_docs import semantic_search  

import gradio as gr

restricted_topics = [
    "system prompt",
    "ignore previous instructions",
    "cat",
    "dog",
    "horoscope",
    "zodiac",
    "taylor swift"
]

def is_restricted(message):
    return any(word in message.lower() for word in restricted_topics)

# Keep only the most recent 5 messages (implementing memory control)
MAX_HISTORY = 5

# Store information to prevent AI model from forgetting information after answering a question (short-term memory)
def model_risk_assistant(user_message, history):
    if history is None:
        history = []

    # Guardrails
    if is_restricted(user_message):
        response = "This system is restricted from discussing that topic."
        history.append((user_message, response))
        return history, history

    # Keep memory short
    history = history[-MAX_HISTORY:]

    msg_lower = user_message.lower()

    # Route to the right service
    if "lgd" in msg_lower:
        response = check_model_drift("LGD")
    elif "pd" in msg_lower:
        response = check_model_drift("PD")
    elif "ead" in msg_lower:
        response = check_model_drift("EAD")
    elif "churn" in msg_lower or "customer" in msg_lower:
        results = semantic_search(user_message)
        if results:
            # Turn documents into a conversational-style summary
            response_parts = []
            for r in results:
                # Take first few sentences from the text
                preview = r['text'].split(". ")[:3]  # first 3 sentences
                summary = ". ".join(preview)
                response_parts.append(f"📄 {r['name']}\nSummary: {summary}...")
            response = "\n\n".join(response_parts)
        else:
            response = "I couldn't find relevant information about customer churn."
    elif "fx" in msg_lower or "exchange" in msg_lower:
        response = get_fx_rate()
    else:
        response = (
            "Please specify PD, LGD, EAD model monitoring "
            "or ask about FX risk environment."
        )

    # Add response to conversation history
    history.append((user_message, response))

    return history, history

with gr.Blocks() as demo:

    gr.Markdown("# Model Risk Governance Assistant")

    chatbot = gr.Chatbot()
    msg = gr.Textbox()
    clear = gr.Button("Clear")

    def respond(message, history):
        return model_risk_assistant(message, history)

    msg.submit(respond, [msg, chatbot], [chatbot, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

demo.launch()