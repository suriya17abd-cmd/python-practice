import json

import requests
from jsonschema import ValidationError, validate


API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:0.5b-instruct"

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string"},
        "definition": {"type": "string"},
        "key_point": {
            "type": "array",
            "items": {"type": "string"},
            "minItems": 3,
            "maxItems": 5,
        },
        "difficulty": {
            "type": "string",
            "enum": ["Beginner", "Intermediate", "Advanced"],
        },
    },
    "required": ["topic", "definition", "key_point", "difficulty"],
    "additionalProperties": False,
}


print("AI GENERATE STRUCTURED STUDY NOTES GENERATOR")
print("-" * 20)
topic = input("Enter the topic: ").strip()

if not topic:
    print("Please enter a topic")
else:
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful Python teacher. "
                "Create accurate beginner-friendly study notes. "
                "Follow the supplied JSON structure."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Create study notes about {topic}. "
                "Provide a short definition and 3 to 5 key points. "
                "Choose an appropriate difficulty level."
            ),
        },
    ]

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "format": OUTPUT_SCHEMA,
        "stream": False,
    }

    try:
        print("Searching on AI...")
        response = requests.post(API_URL, json=payload, timeout=180)
        response.raise_for_status()

        api_data = response.json()
        raw_json = api_data["message"]["content"]
        study_notes = json.loads(raw_json)

        print("\nJSON parsed successfully!")
        validate(instance=study_notes, schema=OUTPUT_SCHEMA)
        print("JSON validation successful!")
        print("YOUR AI STUDY NOTES")
        print("-" * 20)
        print(json.dumps(study_notes, indent=4, ensure_ascii=False))
        print("All checks passed")

    except requests.exceptions.ConnectionError:
        print("Could not connect to Ollama. Check that it is running.")
    except requests.exceptions.Timeout:
        print("\nRequest timed out")
    except requests.exceptions.HTTPError:
        print("\nHTTP Error")
        print(response.text)
    except json.JSONDecodeError:
        print("\nAI returned invalid JSON")
    except ValidationError as error:
        print("JSON validation failed:", error.message)
    except KeyError:
        print("Unexpected API response")
    except requests.exceptions.RequestException as error:
        print("\nRequest failed:", error)


