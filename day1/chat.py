from transformers import pipeline
from datetime import datetime

chatbot = pipeline("text-generation", model="gpt2", device=-1, torch_dtype="float32", truncation=True)

# Open the log file in append mode
log_file = open("chat_log.txt", "a")

print("Chatbot started. Type 'quit' or 'exit' to end.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        break

    reply = chatbot(user_input, max_length=60, num_return_sequences=1)[0]["generated_text"]

    # Print and log
    print(f"AI: {reply}")
    log_entry = f"[{datetime.now().isoformat()}]\n You: {user_input}\nAI: {reply}\n\n"
    log_file.write(log_entry)

log_file.close()
print("Chat log saved to chat_log.txt")
