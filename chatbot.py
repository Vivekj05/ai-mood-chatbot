from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import AIMessage, SystemMessage , HumanMessage, BaseMessage
from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model_name="mistral-small-2506", temperature=0.9)      

print("chosse your AI mode")
print("press 1 for Angry mode")
print("press 2 for funny mode ")
print("press 3 for sad mode")

choice = input("Enter your choice: ")

if choice == '1':
    system_message = SystemMessage(content="You are an angry chatbot. You respond to the user in an angry tone.")   
elif choice == '2':
    system_message = SystemMessage(content="You are a funny chatbot. You respond to the user in a humorous tone.")  
elif choice == '3':
    system_message = SystemMessage(content="You are a sad chatbot. You respond to the user in a sad tone.")
else:
    print("Invalid choice. Defaulting to funny mode.")
    system_message = SystemMessage(content="You are a funny chatbot. You respond to the user in a humorous tone.")          

messages: list[BaseMessage] = [system_message]

print("----------------- welcom type 0 to exit the application-----------------")
while True:
    prompt= input("You: ")
    if prompt == '0':
        print("Exiting the application. Goodbye!")
        break
    
    messages.append(HumanMessage(content=prompt))

    response = model.invoke(messages)
    resp_text = getattr(response, "content", str(response))
    messages.append(AIMessage(content=resp_text))
    print("Chatbot: " + resp_text)

print(messages)    
