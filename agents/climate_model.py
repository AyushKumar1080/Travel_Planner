from agents.state import TravelState
from utils.model import llm 
from prompts_and_parsers.climate_model_prompt import prompt,parser

def find_climate(state: TravelState):
    
    chain = prompt| llm | parser
    
    result = chain.invoke({"preferences": state["preference"]})

    return {"climate": result.climate}