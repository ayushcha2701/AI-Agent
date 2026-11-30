from openai import OpenAI
import os
from similarity import cosin_similarity


client = OpenAI(
        base_url = os.getenv("BASE_URL"),
        api_key = os.getenv("API_KEY")    
)

def document_embedded(text1, text2):

        response1 = client.embeddings.create(
                model = os.getenv("EMBEDDED_MODEL"),
                input =  text1               
                
        )

        response2 = client.embeddings.create(
                model = os.getenv("EMBEDDED_MODEL"),
                input = text2
        )


        return cosin_similarity(response1.data[0].embedding, response2.data[0].embedding)
