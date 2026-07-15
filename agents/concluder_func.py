from agents.state import TravelState
from utils.model import llm
from prompts_and_parsers.concluder_func_prompt import prompt,parser

def concluder(state: TravelState):

    chain = prompt | llm | parser

    result = chain.invoke({
        "query": state["query"],
        "location_query": state["location_query"],
        "preferences": state["preference"],
        "climate": state["climate"],
        "location": state["location"],
        "travel_time": state["travel_time"],
        "cost_culinary": state["cost_culinary"],
        "cost_accom": state["cost_accom"]
    })

    return {
        "final_preference": result.final_preference,
        "final_location": result.final_location,
        "final_climate": result.final_climate,
        "final_weather": result.final_weather
    }