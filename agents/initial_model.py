from agents.state import TravelState
from utils.model import llm 
from prompts_and_parsers.initial_model_prompt import prompt,parser

def ask_question(state: TravelState):
    
    chain = prompt | llm | parser

    result = chain.invoke({"query": state["query"],"location": state["location_query"]})

    return {"preference": result.preference}