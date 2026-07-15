from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Final_Output(BaseModel):
    final_preference: str = Field(description="Best travel destination.")
    final_location: str = Field(description="Geographical description of the chosen destination.")
    final_climate: str = Field(description="Climate of the chosen destination.")
    final_weather: str = Field(description="Reason why this destination is the best choice.")

parser = PydanticOutputParser(pydantic_object=Final_Output)

prompt = PromptTemplate(
    template="""
You are an expert travel planner.

User's current location:
{location_query}

User's travel request:
{query}

Below are four recommended destinations and their details.

Destinations:
{preferences}

Climate:
{climate}

Geographical Conditions:
{location}

Estimated Travel Time:
{travel_time}

Estimated Food Cost (INR):
{cost_culinary}

Estimated Accommodation Cost (INR):
{cost_accom}

Task:
- Compare all four destinations.
- Consider the user's travel preferences carefully.
- Evaluate each destination based on:
  • Suitability for the user's request
  • Climate
  • Geographical conditions
  • Travel time from the user's location
  • Overall affordability (food + accommodation)
- Select the SINGLE destination that best satisfies the user's requirements.
- Do not simply choose the cheapest destination unless it is also the best match for the user's preferences.
- Provide a brief recommendation (2–4 sentences) explaining why it is the best choice.

Return the response strictly in the format specified below.

{format_instruction}
""",
    input_variables=[
        "query",
        "location_query",
        "preferences",
        "climate",
        "location",
        "travel_time",
        "cost_culinary",
        "cost_accom"
    ],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)