from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from prompt import SYSTEMPROMPT
from config import open_api_key
class batteryagent():
    def __init__(self):
         self.llm = ChatOpenAI(
            temperature=0,
            openai_api_key=open_api_key,
            model="gpt-4o-mini"
        )
    def run (self):
        battery =int(input("enter percentage"))
        message=[
            SystemMessage(content=SYSTEMPROMPT),
            HumanMessage(content=f"Battery level is {battery}%")
        ]
        response = self.llm(message)

        print("\n🤖 Agent Decision:\n")
        print(response.content)