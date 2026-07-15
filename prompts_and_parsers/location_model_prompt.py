from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Location_Returner(BaseModel):
    location: list[str] = Field(description="Exactly 4 geographical descriptions.")

parser = PydanticOutputParser(pydantic_object=Location_Returner)

prompt = PromptTemplate(
    template="""
You are an expert travel planner.

Travel destinations:
{preferences}

Task:
- For each destination, provide a brief geographical description.
- Keep the descriptions in the same order as the input destinations.
- Mention only the geographical features or terrain (e.g., mountains, beaches, desert, plateau, forest, valley, island).
- Do not mention climate, tourist attractions, food, hotels, or activities.
- Keep each description under 15 words.

Return the response strictly in the format specified below.

{format_instruction}
""",
    input_variables=["preferences"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)