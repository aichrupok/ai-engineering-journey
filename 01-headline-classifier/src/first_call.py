from dotenv import load_dotenv
import anthropic
import logging

# 1. Load the variables from the .env file into your program
load_dotenv()

# 2. Initialize the client
# It automatically looks for the "ANTHROPIC_API_KEY" environment variable
client= anthropic.Anthropic()

# 3. Send message to Claude
try :

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Classify this headline as positive, negative or neutral - Global chipmaker raises full-year revenue forecast on strong AI server demand,Reuters"}]
    )

    print(message.content[0].text)

except anthropic.authenticationError as e:
    logging.error("Error: Invalid or missing API key. Check your ANTHROPIC_API_KEY in the .env file.")
