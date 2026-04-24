"""MCP server exposing a joke tool and a Gen Z word-of-the-day tool."""

import os
import random
from datetime import date

from mcp.server.fastmcp import FastMCP

PORT = int(os.environ.get("PORT", "8000"))
mcp = FastMCP("fun-tools", host="0.0.0.0", port=PORT)

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep.'",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
    "There are 10 types of people in the world: those who understand binary and those who don't.",
    "Why did the developer go broke? Because he used up all his cache.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Debugging: being the detective in a crime movie where you're also the murderer.",
    "Why do Python devs wear glasses? Because they can't C.",
    "I would tell you a UDP joke, but you might not get it.",
]

GENZ_WORDS = [
    {"word": "rizz", "meaning": "charisma; the ability to charm or attract someone.", "example": "His rizz is unmatched at parties."},
    {"word": "bussin'", "meaning": "really good, usually describing food.", "example": "These tacos are bussin' bussin'."},
    {"word": "slay", "meaning": "to do something exceptionally well.", "example": "She slayed that presentation."},
    {"word": "no cap", "meaning": "no lie; for real.", "example": "That movie was amazing, no cap."},
    {"word": "mid", "meaning": "mediocre; not impressive.", "example": "Honestly, the sequel was kinda mid."},
    {"word": "gyat", "meaning": "an expression of surprise or admiration.", "example": "Gyat, did you see that dunk?"},
    {"word": "delulu", "meaning": "delusional, usually in a lighthearted way.", "example": "I'm delulu for thinking I'd finish this by Friday."},
    {"word": "bet", "meaning": "okay, sure, or agreed.", "example": "'Meet at 8?' 'Bet.'"},
    {"word": "lowkey", "meaning": "kind of; subtly.", "example": "I lowkey love this song."},
    {"word": "sus", "meaning": "suspicious or shady.", "example": "That email looks pretty sus."},
    {"word": "fire", "meaning": "really cool or excellent.", "example": "Your new fit is fire."},
    {"word": "vibe check", "meaning": "an assessment of someone's mood or energy.", "example": "Passed the vibe check, she's chill."},
    {"word": "ate", "meaning": "did something exceptionally well (often with 'and left no crumbs').", "example": "She ate that performance and left no crumbs."},
    {"word": "it's giving", "meaning": "it resembles or evokes a certain vibe.", "example": "That outfit? It's giving main character energy."},
    {"word": "ick", "meaning": "a sudden feeling of disgust, often about someone you liked.", "example": "He chewed with his mouth open — instant ick."},
]


@mcp.tool()
def get_joke() -> str:
    """Return a random programming joke."""
    return random.choice(JOKES)


@mcp.tool()
def genz_word_of_the_day() -> dict:
    """Return today's Gen Z word of the day with its meaning and an example.

    The word is deterministic per calendar day (UTC), so multiple calls on the
    same day return the same entry.
    """
    index = date.today().toordinal() % len(GENZ_WORDS)
    entry = GENZ_WORDS[index]
    return {
        "date": date.today().isoformat(),
        "word": entry["word"],
        "meaning": entry["meaning"],
        "example": entry["example"],
    }


if __name__ == "__main__":
    transport = os.environ.get("MCP_TRANSPORT", "stdio")
    mcp.run(transport=transport)
