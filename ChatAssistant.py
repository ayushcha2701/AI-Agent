from openai import OpenAI
from dotenv import load_dotenv
import os


#load configuration
load_dotenv()


#create Ai client
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)


##add a list to keep the asnwer and question memory
msg =[]

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "quit":
        print("\n AI: Goodbye! Have a great day")
        break
    
    msg.append({
         "role" : "user",
         "content": user_input   
            })
    
    response = client.chat.completions.create(

        model = os.getenv("MODEL"),
       
        messages=msg
    )
    ai_reply = response.choices[0].message.content
    msg.append({
        "role" : "assistant",
        "content": ai_reply
    })

   