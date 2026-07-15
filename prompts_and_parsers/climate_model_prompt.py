from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser

class Climate_Returner(BaseModel):
    climate: list[str] = Field(description="Exactly 4 climate descriptions, one for each destination.")

parser = PydanticOutputParser(pydantic_object=Climate_Returner)
     
prompt = PromptTemplate(
    template="""
You are an expert travel planner.

Travel destinations:
{preferences}

Task:
- Determine the typical climate for each destination.
- Return one climate description for each destination.
- Keep the same order as the input destinations.

Output Rules:
- Use short climate descriptions (2–5 words).
- Mention only the climate (e.g., "Cool and pleasant", "Hot and humid", "Cold and snowy", "Warm and dry").
- Do not include explanations, seasons, temperatures, or additional information.

Return the response strictly in the format specified below.

{format_instruction}
""",
    input_variables=["preferences"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)