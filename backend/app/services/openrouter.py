import os
import json
import uuid
import google.generativeai as genai
from dotenv import load_dotenv
from ..models import Question

# Explicitly load .env file
load_dotenv()

# Configure Google Generative AI
# We check for GOOGLE_API_KEY first, then OPENROUTER_API_KEY
api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("OPENROUTER_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
else:
    print("CRITICAL: No API Key found in environment variables.")

def generate_questions(topic: str, count: int, difficulty: str) -> list[dict]:
    
    # Simple file logging to debug
    with open("debug_log.txt", "a") as f:
        f.write(f"\n\n=== Generating questions for topic: {topic}, count: {count}, difficulty: {difficulty} ===\n")
        masked_key = f"{api_key[:5]}...{api_key[-4:]}" if api_key else "None"
        f.write(f"Using Direct Google API. Key present: {bool(api_key)}. Key: {masked_key}\n")
        
    print(f"=== Generating questions for topic: {topic}, count: {count}, difficulty: {difficulty} ===")
    
    if not api_key or api_key == "paste_your_key_here":
        print("Warning: API Key not set. Returning mock data.")
        return _generate_mock_questions(count, topic)

    system_prompt = """
    You are an English language exam question setter for Indian college students.
    Generate MCQ questions strictly in JSON format.
    The output must be a JSON array of objects matching this schema:
    {
      "id": "unique_string",
      "type": "mcq_grammar" | "mcq_vocabulary" | "idiom_phrase" | "para_jumble" | "indianism",
      "topic": "string",
      "prompt": "question text",
      "options": [{"id": "a", "text": "..."}, {"id": "b", "text": "..."}, {"id": "c", "text": "..."}, {"id": "d", "text": "..."}],
      "correctOptionId": "a" | "b" | "c" | "d",
      "explanation": "short explanation",
      "metadata": {"difficulty": "easy" | "medium" | "hard"}
    }
    Do not include markdown formatting like ```json ... ```. Just the raw JSON array.
    IMPORTANT: Generate ONLY questions about the specified topic. Do not mix different topics.
    """

    # Map display topics to AI-friendly prompts
    topic_map = {
        "Active & Passive Voice": "Active and Passive Voice (converting between active and passive voice)",
        "Error Detection": "identifying grammatical errors in sentences (Spotting Errors)",
        "Idioms & Phrases": "Idioms and Phrases",
        "Prefixes, Suffixes & Roots": "English Morphology (Prefixes, Suffixes, and Root words)",
        "Para Jumbles": "Para Jumbles (Sentence Rearrangement)",
        "Indianism": "Common Indianisms in English (Indian English errors)"
    }
    
    ai_topic = topic_map.get(topic, topic)

    if topic == "All Topics":
        user_prompt = f"Generate {count} {difficulty} level English questions covering a mix of: Tense, Subject-Verb Agreement, Conditionals, Modals, Active-Passive Voice, Articles, Prepositions, Conjunctions, Vocabulary, Idioms and Phrases, Para Jumbles, Sentence Correction, and Indianisms. Ensure variety across these topics."
    else:
        user_prompt = f"Generate {count} {difficulty} level English questions ONLY about '{ai_topic}'. All questions must focus exclusively on {ai_topic}. Do not include questions from other topics."

    models_to_try = [
        'gemini-2.5-flash',
        'gemini-2.0-flash',
        'gemini-2.0-flash-exp',
        'gemini-1.5-flash',
        'gemini-1.5-pro'
    ]

    for model_name in models_to_try:
        try:
            print(f"Attempting with model: {model_name}")
            with open("debug_log.txt", "a") as f:
                f.write(f"Attempting with model: {model_name}\n")
            
            model = genai.GenerativeModel(model_name)
            
            # Combine system and user prompt for Gemini
            full_prompt = f"{system_prompt}\n\n{user_prompt}"
            
            print(f"Sending request to Google Gemini ({model_name})...")
            # Add timeout to prevent hanging
            response = model.generate_content(full_prompt, request_options={'timeout': 30})
            
            print("Response received.")
            content = response.text
            
            # Log raw response
            with open("debug_log.txt", "a") as f:
                f.write(f"Raw Response ({model_name}): {content[:1000]}...\n")

            # Robust JSON extraction
            try:
                # Find the first '[' and the last ']'
                start_index = content.find('[')
                end_index = content.rfind(']')
                
                if start_index != -1 and end_index != -1 and end_index > start_index:
                    json_str = content[start_index:end_index+1]
                    questions_data = json.loads(json_str)
                else:
                    # Fallback to simple cleanup if brackets not found (unlikely for list)
                    cleaned_content = content.replace("```json", "").replace("```", "").strip()
                    questions_data = json.loads(cleaned_content)
            except json.JSONDecodeError as e:
                print(f"JSON Decode Error with {model_name}: {e}")
                with open("debug_log.txt", "a") as f:
                    f.write(f"JSON Parse Error with {model_name}. Content: {content}\nError: {e}\n")
                continue # Try next model
            
            # Ensure it's a list
            if isinstance(questions_data, dict) and "questions" in questions_data:
                questions_data = questions_data["questions"]
                
            # Add IDs if missing and validate structure
            final_questions = []
            for q in questions_data:
                if isinstance(q, dict):
                    q['id'] = str(uuid.uuid4())
                    final_questions.append(q)
                
            if len(final_questions) > 0:
                print(f"Successfully parsed {len(final_questions)} questions using {model_name}")
                return final_questions[:count]
                
        except Exception as e:
            print(f"Error with Google API model {model_name}: {e}")
            with open("debug_log.txt", "a") as f:
                f.write(f"Exception with Google API model {model_name}: {e}\n")
            continue # Try next model

    print("All Google models failed. Returning mock data.")
    with open("debug_log.txt", "a") as f:
        f.write("All Google models failed. Returning mock data.\n")
    return _generate_mock_questions(count, topic)

def _generate_mock_questions(count, topic):
    # Fallback mock data
    questions = []
    for i in range(count):
        questions.append({
            "id": str(uuid.uuid4()),
            "type": "mcq_grammar",
            "topic": topic or "General",
            "prompt": f"Mock Question {i+1} about {topic}",
            "options": [
                {"id": "a", "text": "Option A"},
                {"id": "b", "text": "Option B"},
                {"id": "c", "text": "Option C"},
                {"id": "d", "text": "Option D"}
            ],
            "correctOptionId": "a",
            "explanation": "This is a mock explanation.",
            "metadata": {"difficulty": "medium"}
        })
    return questions
