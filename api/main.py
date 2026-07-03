"""StreakUp API — reference build for "The Backend API, Part 1" (topic 201/030).

This is the two-endpoint slice the chapter walks you through: GET /habits and
POST /habits, with habits stored IN MEMORY (a plain list that resets every time you
restart the server). The real database arrives in "The Backend API, Part 2".

Compare this against your own build *after* you've written it — don't paste it.

Run:  uvicorn main:app --reload   ->   open http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="StreakUp API")


# ---- Contract shapes (from Part 2) --------------------------------------------
class HabitCreate(BaseModel):
    """The body of POST /habits — a habit-create request has just a name."""
    name: str


class HabitOut(BaseModel):
    """Every habit the API returns. New habits default to streak 0, not done."""
    id: int
    name: str
    current_streak: int = 0
    done_today: bool = False


# ---- In-memory store (resets on restart; the real DB is Part 2) ---------------
habits: list[dict] = []


def next_id() -> int:
    """The next habit id: 1 for the first, then one more than the last."""
    return (habits[-1]["id"] + 1) if habits else 1


# ---- Endpoints ----------------------------------------------------------------
@app.get("/habits", response_model=list[HabitOut])
def list_habits():
    """Return every habit as a JSON list (200). Empty list [] is valid, not an error."""
    return habits


@app.post("/habits", status_code=201, response_model=HabitOut)
def create_habit(payload: HabitCreate):
    """Create a habit from {"name": ...} and return it with status 201."""
    habit = {
        "id": next_id(),
        "name": payload.name,
        "current_streak": 0,
        "done_today": False,
    }
    habits.append(habit)
    return habit
