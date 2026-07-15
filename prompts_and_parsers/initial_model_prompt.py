from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Preference_Returner(BaseModel):
    preference: list[str] = Field(description="Exactly 4 travel destinations.")

parser = PydanticOutputParser(pydantic_object=Preference_Returner)

prompt = PromptTemplate(
    template="""
You are an expert travel planner.

Current location:
{location}

Travel request:
{query}

Instructions:
- Understand the user's travel preferences.
- Recommend exactly 4 destinations.
- Recommend destinations that are practical to travel to from the user's current location.
- Consider factors such as budget, trip duration, season, and activities mentioned by the user.
- Return only destination names.
- Do not include numbering, explanations, markdown, or additional text.

{format_instruction}
""",
    input_variables=["query", "location"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)