from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import logging

from graph import workflow

logger = logging.getLogger(__name__)

app = FastAPI(title="AI Travel Planner")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/travel")
async def travel(
    query: str = Form(...),
    location_query: str = Form(...)
):
    try:

        state = {
            "query": query,
            "location_query": location_query
        }

        result = workflow.invoke(state)

        return {

            # Initial Agent
            "destinations": result["preference"],

            # Parallel Agents
            "location": result["location"],
            "climate": result["climate"],
            "travel": result["travel_time"],
            "food_cost": result["cost_culinary"],
            "hotel_cost": result["cost_accom"],

            # Concluder
            "best_destination": result["final_preference"],
            "best_location": result["final_location"],
            "best_climate": result["final_climate"],
            "recommendation": result["final_weather"]

        }

    except Exception as e:
        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )