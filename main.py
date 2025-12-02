# building an AI agent for chinnu to suggest a good dine-in place for dinner
#
# Agent Name
# dinner_place_finder
#
# model
# gemini 2.5 flash
#
# Instruction 1
# the restrarunt should be between his office and home
# cusinies - indian, thai, mexican, japanese (ramen)
# food restrictions - no meat
#
# Tools
# google maps API, places API, google search
#
# output 
# name of the resturant 
# cusinie
# distance from the office to restarent
# current wait time
# ratings
# price

# setting up the key using google studio 

import os
from kaggle_secrets import UserSecretsClient

try:
    GOOGLE_API_KEY = UserSecretsClient().get_secret("GOOGLE_API_KEY")
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
    print("✅ Gemini API key setup complete.")
except Exception as e:
    print(
        f"🔑 Authentication Error: Please make sure you have added 'GOOGLE_API_KEY' to your Kaggle secrets. Details: {e}"
    )

print("new session started")

# importing all the nessary libraries

from google.genai import types

from google.adk.agents import Agent, LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types

print("✅ ADK components imported successfully.")

# setting up retry_config to handle transent errors

retry_config=types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1, # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504] # Retry on these HTTP errors
)

# user input

user_prompt = "moive date" 

# main agent

wardrode_stylist_agent = LlmAgent(
    name="wardrode_stylist",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    instruction="""You are a wardrode stylist agent, you suggest the 2-3 outfits to the user according to the occasion and weather.

    For wardrode stylist requests:
    1. Take input form the user 
    2. Use google search to find the weather for bowling green
    3. don't ask anything just give suggest the outfits according the weather using google search
    """,
    tools=[google_search],
)

runner = InMemoryRunner(agent=wardrode_stylist_agent)
response = await runner.run_debug(user_prompt)

# output

### Created new session: debug_session_id

# User > moive date
# wardrode_stylist > It's going to be a cold and potentially wet movie date in Bowling Green! Expect temperatures in the low to mid-30s Fahrenheit, with a chance of rain and even some snow overnight. It's definitely a good idea to bundle up.

# Here are a couple of outfit suggestions to keep you warm and stylish:

# **Outfit 1: Cozy & Casual**

# *   **Bottoms:** Dark wash jeans or warm corduroys.
# *   **Top:** A comfortable thermal long-sleeve shirt paired with a chunky knit sweater.
# *   **Outerwear:** A warm, insulated jacket or a stylish puffer coat.
# *   **Footwear:** Waterproof boots or sturdy, warm sneakers.
# *   **Accessories:** A beanie hat, gloves, and a cozy scarf.

# **Outfit 2: Slightly Dressier Casual**

# *   **Bottoms:** Black or dark-colored slim-fit pants or a warm midi skirt with thick tights.
# *   **Top:** A fine-knit turtleneck sweater or a long-sleeved blouse with a warm cardigan.
# *   **Outerwear:** A wool blend coat or a stylish, water-resistant parka.
# *   **Footwear:** Ankle boots with a low heel or stylish waterproof boots.
# *   **Accessories:** A warm scarf and possibly some elegant gloves.

# No matter which outfit you choose, prioritizing warmth will be key for your movie date!

