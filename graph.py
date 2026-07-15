from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv
from agents.state import TravelState
from agents.initial_model import ask_question
from agents.location_model import find_location
from agents.climate_model import find_climate
from agents.travel_model import travel_lapse
from agents.accomodation_culinary import acc_culi
from agents.concluder_func import concluder

load_dotenv()

graph = StateGraph(TravelState)

graph.add_node('ask_question',ask_question)
graph.add_node('find_climate',find_climate)
graph.add_node('find_location',find_location)
graph.add_node('travel_lapse',travel_lapse)
graph.add_node('accomodation_and_culinary',acc_culi)
graph.add_node('concluder',concluder)

graph.add_edge(START,'ask_question')
graph.add_edge('ask_question','find_climate')
graph.add_edge('ask_question','find_location')
graph.add_edge('ask_question','travel_lapse')
graph.add_edge('ask_question','accomodation_and_culinary')
graph.add_edge('find_location','concluder')
graph.add_edge('find_climate','concluder')
graph.add_edge('travel_lapse','concluder')
graph.add_edge('accomodation_and_culinary','concluder')
graph.add_edge('concluder',END)

workflow = graph.compile()