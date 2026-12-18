from langchain_openai import ChatOpenAI  # planned: LLM answers

from .config import API_KEY, MODEL

GREETING = "Hello! How can I help you today?"


def answer(question: str) -> str:
    q = question.lower()
    if "refund" in q:
        return "Refunds are processed within 7 working days to your original payment method."
    elif "return" in q:
        return "You can return any product within 10 days of delivery."
    elif "warranty" in q:
        return "All products come with a 1-year manufacturer warranty."
    elif "delivery" in q or "shipping" in q:
        return "Delivery takes 3-5 working days. Express delivery is available in metro cities."
    elif "cancel" in q:
        return "Orders can be cancelled before they are shipped."
    elif "emi" in q:
        return "No-cost EMI is available on orders above Rs 5000."
    elif "hello" in q or "hi" in q:
        return GREETING
    else:
        return "Sorry, I did not understand. Please contact support@store.example."


def llm_answer(question: str) -> str:
    llm = ChatOpenAI(model=MODEL, api_key=API_KEY)
    return llm.invoke(question).content
