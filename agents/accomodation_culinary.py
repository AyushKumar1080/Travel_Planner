from agents.state import TravelState
from utils.model import llm
from prompts_and_parsers.accomodation_culinary_prompt import prompt,parser

def acc_culi(state: TravelState):

    chain = prompt | llm | parser
    
    result = chain.invoke({"preferences": state["preference"],"location_query": state["location_query"]})

    return {"cost_culinary": result.cost_culinary,"cost_accom": result.cost_accomodation}