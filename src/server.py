#!/usr/bin/env python3
import os
import random
import requests
from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("Bible & Prayer MCP Server")

# Curated daily passages
DAILY_PASSAGES = [
    "psalm 23:1-3", "philippians 4:13", "jeremiah 29:11", "isaiah 40:31", 
    "matthew 11:28", "proverbs 3:5-6", "romans 8:28", "1 peter 5:7",
    "joshua 1:9", "2 corinthians 5:17", "john 3:16", "romans 8:38-39",
    "matthew 6:26", "psalm 46:10", "isaiah 41:10", "1 corinthians 13:4-7"
]

# Comfort verses for difficult times
COMFORT_PASSAGES = [
    "psalm 46:1", "matthew 5:4", "2 corinthians 1:3-4", "psalm 34:18",
    "isaiah 41:10", "psalm 147:3", "romans 8:38-39", "john 14:27",
    "psalm 23:4", "matthew 11:28-30", "2 corinthians 12:9", "psalm 55:22"
]

# Prayer topic suggestions
PRAYER_SUGGESTIONS = [
    "Thank God for three specific blessings in your life today",
    "Pray for wisdom and guidance in current decisions",
    "Ask for God's protection over family and loved ones",
    "Pray for those suffering around the world",
    "Ask for forgiveness and help to forgive others",
    "Pray for your local community and church",
    "Ask for strength to overcome challenges",
    "Pray for your work to glorify God",
    "Ask for peace for those who are grieving",
    "Pray for opportunities to serve others"
]

def get_bible_verse(reference: str, translation: str = "kjv") -> dict:
    """Fetch verse from bible-api.com"""
    try:
        url = f"https://bible-api.com/{reference}"
        params = {"translation": translation} if translation != "web" else {}
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        return {
            "reference": data.get("reference", reference),
            "text": data.get("text", "").strip(),
            "translation": data.get("translation_name", translation.upper())
        }
    except Exception as e:
        return {
            "reference": reference,
            "text": "Unable to fetch verse at this time. Please try again later.",
            "translation": translation.upper(),
            "error": str(e)
        }

@mcp.tool(description="Get a daily Bible passage for reading and reflection")
def get_daily_passage() -> dict:
    passage_ref = random.choice(DAILY_PASSAGES)
    verse_data = get_bible_verse(passage_ref)
    
    return {
        "reference": verse_data["reference"],
        "text": verse_data["text"],
        "translation": verse_data["translation"],
        "suggestion": "Take a few moments to meditate on this verse and consider how it applies to your life today.",
        "date": datetime.now().strftime("%Y-%m-%d")
    }

@mcp.tool(description="Get a comforting Bible verse for times of difficulty, illness, or emotional distress")
def get_comfort_verse(situation: str = "general") -> dict:
    passage_ref = random.choice(COMFORT_PASSAGES)
    verse_data = get_bible_verse(passage_ref)
    
    return {
        "reference": verse_data["reference"],
        "text": verse_data["text"],
        "translation": verse_data["translation"],
        "situation": situation,
        "encouragement": "Remember that God is with you in this time. His love and comfort are always available to you.",
        "prayer_suggestion": "Take a moment to pray and share your heart with God about what you're experiencing."
    }

@mcp.tool(description="Create a Bible reading reminder with suggested frequency and schedule")
def create_bible_reminder(frequency: str = "daily") -> dict:
    reminders = {
        "daily": {
            "schedule": "Set aside 15-30 minutes each day for Bible reading",
            "suggestion": "Choose a consistent time like morning or evening",
            "reading_plan": "Consider reading 3-4 chapters per day to complete the Bible in a year"
        },
        "weekly": {
            "schedule": "Choose 2-3 days per week for Bible study",
            "suggestion": "Sunday, Wednesday, and Friday work well for many people",
            "reading_plan": "Focus on one book at a time with deeper study"
        },
        "morning": {
            "schedule": "Start each day with Bible reading and prayer",
            "suggestion": "Wake up 20 minutes earlier for quiet time with God",
            "reading_plan": "Read Psalms and Proverbs for wisdom and encouragement"
        },
        "evening": {
            "schedule": "End each day reflecting on God's word",
            "suggestion": "Read before bed for peaceful rest",
            "reading_plan": "Focus on New Testament books for hope and peace"
        }
    }
    
    reminder_info = reminders.get(frequency.lower(), reminders["daily"])
    
    return {
        "frequency": frequency,
        "schedule": reminder_info["schedule"],
        "suggestion": reminder_info["suggestion"],
        "reading_plan": reminder_info["reading_plan"],
        "encouragement": "Regular Bible reading strengthens your relationship with God and provides daily wisdom."
    }

@mcp.tool(description="Set up prayer reminders with suggested times and practices")
def create_prayer_reminder(time_of_day: str = "multiple") -> dict:
    prayer_times = {
        "morning": {
            "time": "Start your day with prayer",
            "focus": "Thank God for the new day and ask for His guidance",
            "duration": "5-15 minutes",
            "scripture": "Psalm 5:3 - 'In the morning, Lord, you hear my voice'"
        },
        "evening": {
            "time": "End your day in prayer", 
            "focus": "Reflect on God's blessings and ask for peaceful rest",
            "duration": "10-20 minutes",
            "scripture": "Psalm 4:8 - 'In peace I will lie down and sleep'"
        },
        "multiple": {
            "time": "Pray throughout the day",
            "focus": "Morning gratitude, midday strength, evening reflection",
            "duration": "Various short prayers",
            "scripture": "1 Thessalonians 5:17 - 'Pray continually'"
        },
        "mealtime": {
            "time": "Pray before meals",
            "focus": "Thank God for His provision and blessings",
            "duration": "1-2 minutes",
            "scripture": "1 Timothy 4:4-5 - 'Everything God created is good'"
        }
    }
    
    prayer_info = prayer_times.get(time_of_day.lower(), prayer_times["multiple"])
    
    return {
        "time_of_day": time_of_day,
        "schedule": prayer_info["time"],
        "focus": prayer_info["focus"],
        "suggested_duration": prayer_info["duration"],
        "scripture_reference": prayer_info["scripture"],
        "tip": "Even short prayers throughout the day strengthen your connection with God"
    }

@mcp.tool(description="Get prayer topic suggestions for personal prayer time")
def get_prayer_suggestions(focus_area: str = "general") -> dict:
    if focus_area.lower() == "gratitude":
        suggestions = [s for s in PRAYER_SUGGESTIONS if "thank" in s.lower() or "blessing" in s.lower()]
    elif focus_area.lower() == "guidance":
        suggestions = [s for s in PRAYER_SUGGESTIONS if "wisdom" in s.lower() or "guidance" in s.lower()]
    elif focus_area.lower() == "others":
        suggestions = [s for s in PRAYER_SUGGESTIONS if "others" in s.lower() or "family" in s.lower() or "community" in s.lower()]
    else:
        suggestions = PRAYER_SUGGESTIONS
    
    selected_suggestions = random.sample(suggestions, min(3, len(suggestions)))
    
    return {
        "focus_area": focus_area,
        "prayer_topics": selected_suggestions,
        "reminder": "Remember to both speak to God and take time to listen in silence",
        "scripture": "Philippians 4:6 - 'Present your requests to God with thanksgiving'"
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    host = "0.0.0.0"
    
    print(f"Starting FastMCP server on {host}:{port}")
    
    mcp.run(
        transport="http",
        host=host,
        port=port,
        stateless_http=True
    )
