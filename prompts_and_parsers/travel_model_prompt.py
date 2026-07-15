from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Travel_Returner(BaseModel):
    travel_time: list[str] = Field(description="Exactly 4 travel times.")

parser = PydanticOutputParser(pydantic_object=Travel_Returner)

prompt = PromptTemplate(
    template="""
You are an expert travel planner.

User's current location:
{location_query}

Travel destinations:
{preferences}

Task:
- Estimate the approximate travel time from the user's current location to each destination.
- Assume the most practical and commonly used mode of transportation.
- Keep the travel times realistic.
- Return one travel time for each destination in the same order as the input destinations.

Output Rules:
- Do not include explanations or additional text.
- Use only the following formats:
  - "2 hours"
  - "5 hours 30 minutes"
  - "1 day 4 hours"
  - "2 days"

Return the response strictly in the format specified below.

{format_instruction}
""",
    input_variables=["preferences", "location_query"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)