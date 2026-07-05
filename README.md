# StreakUp — reference build

The **reference implementation of StreakUp**, the habit-tracker app you build in the
**maang.io AI-Native Builder** course. As you move through the course, this repo grows
the same way your app does — one lesson at a time.

Every lesson's end state is a **git tag**, so you can jump to exactly where your app
should be, and diff one lesson against the next.

> **How to use this (read first):** build it *yourself* first — write your own
> prompt, let the AI generate the code, run it — **then** come here and compare. This
> is a mentor's version to check your work against, **not** an answer key to paste.
> The whole skill the course teaches is *directing and verifying* the AI; copying
> this repo skips it. When yours differs, ask why — sometimes yours is better.

## Get the code

```bash
git clone https://github.com/maang-io/maang.io.streakup-reference
cd maang.io.streakup-reference
git checkout v201-api-1        # the exact state after a given lesson (see the map below)
git diff v201-db v201-api-1    # see what one lesson added
```

Not comfortable with Git yet? On GitHub, switch to the tag and use **Code →
Download ZIP**. (You'll learn Git properly in the course — then come back and clone.)

## Run it

```bash
cd api
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload                            # open http://127.0.0.1:8000/docs
```

Sample calls (and the responses you should get) are in [`api/requests.http`](api/requests.http).

## Tag → lesson map

| Tag | Course lesson | What's in it |
|-----|---------------|--------------|
| `v201-api-1` | 201 · The Backend API, Part 1 | FastAPI app with `GET`/`POST /habits`, in-memory |

*(More tags land here as the course is authored — database, web frontend, mobile,
deployment, capstone.)*

## Layout

```
api/     FastAPI backend (Python)      — from tier 201
web/     React web app                 — (arrives in 201)
mobile/  React Native / Expo app       — (arrives in 301)
infra/   deployment configuration      — (arrives in 301)
```

## Status

CI builds the app and runs smoke tests on every push, so the code here always runs.

---

*Reference material for the maang.io AI-Native Builder course. © maang.io — all rights
reserved. Course students may use this code to learn and to build their own StreakUp;
please don't redistribute it as your own.*
