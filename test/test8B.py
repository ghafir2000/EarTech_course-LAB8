
import os
import base64
from openai import AzureOpenAI

endpoint = os.getenv("ENDPOINT_URL", "https://ahmadopenai.openai.azure.com/")
deployment = os.getenv("DEPLOYMENT_NAME", "gpt-4.1")
search_endpoint = os.getenv("SEARCH_ENDPOINT", "https://ahmadaisearch2.search.windows.net/")
search_key = os.getenv("SEARCH_KEY", "f4kqniEhcPnw1a7n6FgMXcmpgRmANGpcXpnbR2AVzlAzSeAUDebS")
subscription_key = os.getenv("AZURE_OPENAI_API_KEY", "2CiRXWfPPdEnrHEj3D6BE482TH5pWUoOug1WuvUjYZRDJdvrNYzaJQQJ99BHACYeBjFXJ3w3AAABACOGCeiH")

# Initialize Azure OpenAI client with key-based authentication
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=subscription_key,
    api_version="2025-01-01-preview",
)

# IMAGE_PATH = "YOUR_IMAGE_PATH"
# encoded_image = base64.b64encode(open(IMAGE_PATH, 'rb').read()).decode('ascii')
with open('test/output.json', 'r') as f :
    import json
    out = json.load(f)
    
CV_data = out['content']
content = f"based on the following cv {CV_data}, recommend the best job for me "

# Prepare the chat prompt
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
            "index_name": "bubbly-shoe-4d7gpyp4hv",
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

print(completion.to_json())
with open("test/reslut.json",'w') as f :
    json.dump(completion.to_dict(), f,indent = 4)