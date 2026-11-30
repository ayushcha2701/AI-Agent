from Decision.retriever import load_documents
from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()
from embedded import document_embedded

client= OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY"),
) 

messages = []
document = load_documents()


while True:

    print("Welcome!\n If you want to quit type'Quit'")
    user_input = input("You: ").strip()
   
    if(user_input == "quit"):
        print("GoodBye!!!")
        break

    max = float('-inf') 
    answer=None
    
    for file_name, content in document.items():
       ans = document_embedded(content, user_input)
       if(max < ans):
           max= ans
           answer = file_name

    prompt = f"""Answer the question using the following information.   
                 Context:{document[answer]}
                 Question:{user_input}
                """
    messages.append({
            "role" : "user",
            "content" : prompt
    })
    response = client.chat.completions.create(
         model = os.getenv("MODEL"),
         messages= messages
    )

    ai_reply = response.choices[0].message.content
    messages.append({
        "role" : "assistant",
        "content" : ai_reply
    })

    print("\n AI: ",ai_reply)

