from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Culinary_Accom(BaseModel):
    cost_culinary: list[int] = Field(description="Estimated food cost in INR.")
    cost_accomodation: list[int] = Field(description="Estimated accommodation cost in INR.")

parser = PydanticOutputParser(pydantic_object=Culinary_Accom)
                              
prompt = PromptTemplate(
    template="""
You are an expert travel planner.

User's current location:
{location_query}

Travel destinations:
{preferences}

Task:
- Estimate the total accommodation cost and total food cost for each destination.
- Assume a budget-friendly to mid-range traveler.
- Estimate the total cost for the entire trip based on a typical 5-day stay.
- Return one accommodation cost and one food cost for each destination.
- Keep the same order as the input destinations.

Output Rules:
- Return all costs in Indian Rupees (INR).
- Return ONLY integer values.
- Do not include ₹, commas, decimals, currency names, or explanatory text.
- Do not include ranges or approximate symbols.

Return the response strictly in the format specified below.

{format_instruction}
""",
    input_variables=["preferences", "location_query"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)