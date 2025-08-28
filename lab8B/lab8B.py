
import os
import base64
from openai import AzureOpenAI

endpoint = os.getenv("ENDPOINT_URL", "https://ahmadaihub9454913977.openai.azure.com/")
deployment = os.getenv("DEPLOYMENT_NAME", "gpt-4.1")
search_endpoint = os.getenv("SEARCH_ENDPOINT", "https://ahmadaisearch2.search.windows.net/")
search_key = os.getenv("SEARCH_KEY", "ck1iig0JTz84X51I7q030Te5wTKUy1v9YWTiMGkPBeAzSeCqqtTE")
subscription_key = os.getenv("AZURE_OPENAI_API_KEY", "13DchR1o2CP47n0g5zooMIj1mB9RUnJa4dB9zklNIB32cvVGKO4VJQQJ99BHACYeBjFXJ3w3AAAAACOG7AAC")

# Initialize Azure OpenAI client with key-based authentication
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=subscription_key,
    api_version="2025-01-01-preview",
)

# IMAGE_PATH = "YOUR_IMAGE_PATH"
# encoded_image = base64.b64encode(open(IMAGE_PATH, 'rb').read()).decode('ascii')

with open("lab5\output.json", 'r') as file:
    import json
    data = json.load(file)

CV_data = data['content']
content = f"which job is best for this user, given that this is thier CV \"\" {CV_data} \"\" ??"

print(content)
chat_prompt = [
    {
        "role": "system",
        "content": "You are an AI job recommender that helps people find the best job for them."    
    },
    {
        "role": "user",
        "content": content
    }
        
    
]

# Include speech result if speech is enabled
messages = chat_prompt

# Generate the completion
completion = client.chat.completions.create(
    model=deployment,
    messages=messages,
    max_tokens=13107,
    temperature=0.7,
    top_p=0.95,
    frequency_penalty=0,
    presence_penalty=0,
    stop=None,
    stream=False,
    extra_body={
      "data_sources": [{
          "type": "azure_search",
          "parameters": {
            "filter": None,
            "endpoint": f"{search_endpoint}",
            "index_name": "tough-muscle-0gr0rj033x",
            "semantic_configuration": "azureml-default",
            "authentication": {
              "type": "api_key",
              "key": f"{search_key}"
            },
            "query_type": "semantic",
            "in_scope": True,
            "strictness": 3,
            "top_n_documents": 5
          }
        }]
    }
)

print(completion.choices[0].message.content)
    
    
with open("result.json", "w") as f:
        json.dump(completion.to_dict(), f, indent=4)
  