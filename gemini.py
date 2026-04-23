from google import genai
import time

API_KEY = "your gemini api key here"
client = genai.Client(api_key=API_KEY)

MODEL_ID = "gemini-2.5-flash-lite" 

chat = client.chats.create(
    model=MODEL_ID,
    config={
        'tools': [{'google_search': {}}],
        'system_instruction': "You are a concise assistant. Use search for real-time facts."
    }
)

def ask_gemini_safe(prompt, retries=3):
    for i in range(retries):
        try:
            response = chat.send_message(prompt)
            return response.text
        except Exception as e:
            if "429" in str(e):
                wait_time = (i + 1) * 10  
                print(f"Rate limit hit. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                return f"An error occurred: {e}"
    
    return "I'm still hitting rate limits. Please wait a minute before asking again."

if __name__ == "__main__":
    print(f"--- Connected to {MODEL_ID} ---")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]: break
        
        answer = ask_gemini_safe(user_input)
        print(f"\nGemini: {answer}")