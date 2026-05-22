from ollama import Client

client = Client()

message = [
    {
        'role':'user',
        'content':'write a Hello world program in python',
    },
]

for part in client.chat('qwen2.5-coder:3b',messages=message,stream=True):
    print(part.message.content,end='',flush=True)