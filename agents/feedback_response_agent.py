from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os
from dotenv import load_dotenv

# Load environment variables to get the API key
load_dotenv()

# Initialize the LLM using Gemini's model
# This agent's core function is to use the LLM for text generation.
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.7)

def generate_response(review_text: str) -> str:
    """
    Generates a context-aware and polite automated reply to a customer review.
    
    This agent handles the prompt engineering and LLM invocation.

    Args:
        review_text: The text of the customer's review.
        
    Returns:
        A string containing the automated reply.
    """
    prompt_template = PromptTemplate(
        input_variables=["review_text"],
        template=(
            "You are an AI assistant for a restaurant named SteamNoodles. "
            "Your task is to analyze a customer review, determine its sentiment "
            "(positive, negative, or neutral), and generate a short, polite, and "
            "context-aware response. Your response should acknowledge the customer's "
            "feedback and maintain a professional tone.\n\n"
            "If the sentiment is positive, express gratitude and encourage a return visit.\n"
            "If the sentiment is negative, apologize sincerely, acknowledge the issue, and "
            "express a desire to improve or make things right.\n"
            "If the sentiment is neutral, thank the customer for their feedback.\n\n"
            "Customer Review: \"{review_text}\"\n"
            "Response:"
        ),
    )
    
    chain = prompt_template | llm
    
    response = chain.invoke({"review_text": review_text})
    
    # Simple post-processing to clean up the response
    return response.content

if __name__ == "__main__":
    # Example usage for demonstration of this agent
    positive_review = "The garlic noodles were fantastic, and the service was incredibly fast!"
    negative_review = "The food was cold and the waiter seemed overwhelmed. Very disappointing."
    neutral_review = "The decor is nice. I tried the soup but it was just okay."
    
    print("--- Positive Review Response ---")
    print(generate_response(positive_review))
    
    print("\n--- Negative Review Response ---")
    print(generate_response(negative_review))
    
    print("\n--- Neutral Review Response ---")
    print(generate_response(neutral_review))
