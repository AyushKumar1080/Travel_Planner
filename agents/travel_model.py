from agents.state import TravelState
from utils.model import llm
from prompts_and_parsers.travel_model_prompt import prompt,parser

def travel_lapse(state: TravelState):

    chain = prompt | llm | parser
    
    result = chain.invoke({"preferences": state["preference"],"location_query": state["location_query"]})

    return {"travel_time": result.travel_time}