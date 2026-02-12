
import uuid
import random

def get_static_questions(topic: str, count: int) -> list[dict]:
    """Returns a list of static questions for the given topic."""
    
    # Comprehensive Question Bank
    all_questions = {
        "Tense": [
            {"prompt": "By the time you reach the station, the train ______.", "options": [{"id": "a", "text": "will leave"}, {"id": "b", "text": "will have left"}, {"id": "c", "text": "would have left"}, {"id": "d", "text": "has left"}], "correctOptionId": "b", "explanation": "Future Perfect Tense: action completed before a future time."},
            {"prompt": "She ______ working here since 2015.", "options": [{"id": "a", "text": "is"}, {"id": "b", "text": "was"}, {"id": "c", "text": "has been"}, {"id": "d", "text": "had been"}], "correctOptionId": "c", "explanation": "Present Perfect Continuous: started in past, continues to present."},
            {"prompt": "If I ______ you, I would not do that.", "options": [{"id": "a", "text": "was"}, {"id": "b", "text": "am"}, {"id": "c", "text": "were"}, {"id": "d", "text": "have been"}], "correctOptionId": "c", "explanation": "Hypothetical conditional (Type 2) uses 'were' for all subjects."},
            {"prompt": "The sun ______ in the east.", "options": [{"id": "a", "text": "rise"}, {"id": "b", "text": "rises"}, {"id": "c", "text": "rose"}, {"id": "d", "text": "rising"}], "correctOptionId": "b", "explanation": "Simple Present for universal truths."},
            {"prompt": "He ______ to the market yesterday.", "options": [{"id": "a", "text": "go"}, {"id": "b", "text": "gone"}, {"id": "c", "text": "went"}, {"id": "d", "text": "goes"}], "correctOptionId": "c", "explanation": "Simple Past for completed past actions."},
            {"prompt": "I ______ him for a long time.", "options": [{"id": "a", "text": "know"}, {"id": "b", "text": "have known"}, {"id": "c", "text": "am knowing"}, {"id": "d", "text": "knew"}], "correctOptionId": "b", "explanation": "Present Perfect for states continuing from past to present."},
            {"prompt": "When I reached home, my mother ______ food.", "options": [{"id": "a", "text": "cooked"}, {"id": "b", "text": "was cooking"}, {"id": "c", "text": "has cooked"}, {"id": "d", "text": "cooks"}], "correctOptionId": "b", "explanation": "Past Continuous for an action in progress at a specific past time."},
            {"prompt": "The train ______ before we reached the station.", "options": [{"id": "a", "text": "left"}, {"id": "b", "text": "has left"}, {"id": "c", "text": "had left"}, {"id": "d", "text": "was leaving"}], "correctOptionId": "c", "explanation": "Past Perfect for the earlier of two past actions."},
            {"prompt": "Look! It ______.", "options": [{"id": "a", "text": "rains"}, {"id": "b", "text": "is raining"}, {"id": "c", "text": "rained"}, {"id": "d", "text": "has rained"}], "correctOptionId": "b", "explanation": "Present Continuous for actions happening right now."},
            {"prompt": "I ______ to London next week.", "options": [{"id": "a", "text": "go"}, {"id": "b", "text": "am going"}, {"id": "c", "text": "have gone"}, {"id": "d", "text": "went"}], "correctOptionId": "b", "explanation": "Present Continuous for fixed future arrangements."}
        ],
        "Active & Passive Voice": [
            {"prompt": "Change to Passive: 'The teacher teaches the students.'", "options": [{"id": "a", "text": "The students are taught by the teacher."}, {"id": "b", "text": "The students were taught by the teacher."}, {"id": "c", "text": "The students is taught by the teacher."}, {"id": "d", "text": "The students are being taught by the teacher."}], "correctOptionId": "a", "explanation": "Simple Present Passive: am/is/are + V3."},
            {"prompt": "Change to Active: 'The cake was eaten by him.'", "options": [{"id": "a", "text": "He eats the cake."}, {"id": "b", "text": "He ate the cake."}, {"id": "c", "text": "He has eaten the cake."}, {"id": "d", "text": "He was eating the cake."}], "correctOptionId": "b", "explanation": "Simple Past Active: V2."},
            {"prompt": "Change to Passive: 'Someone has stolen my pen.'", "options": [{"id": "a", "text": "My pen has been stolen."}, {"id": "b", "text": "My pen had been stolen."}, {"id": "c", "text": "My pen is stolen."}, {"id": "d", "text": "My pen was stolen."}], "correctOptionId": "a", "explanation": "Present Perfect Passive: has/have + been + V3."},
            {"prompt": "Change to Passive: 'Who wrote this book?'", "options": [{"id": "a", "text": "By whom is this book written?"}, {"id": "b", "text": "By whom was this book written?"}, {"id": "c", "text": "Who was written this book?"}, {"id": "d", "text": "By whom has this book been written?"}], "correctOptionId": "b", "explanation": "Past Passive Question: By whom + was/were + object + V3?"},
            {"prompt": "Change to Active: 'Let the door be shut.'", "options": [{"id": "a", "text": "Shut the door."}, {"id": "b", "text": "You shut the door."}, {"id": "c", "text": "Let us shut the door."}, {"id": "d", "text": "The door should be shut."}], "correctOptionId": "a", "explanation": "Imperative Sentence Passive: Let + object + be + V3 -> Active: V1 + Object."},
            {"prompt": "Change to Passive: 'They are building a house.'", "options": [{"id": "a", "text": "A house is built by them."}, {"id": "b", "text": "A house is being built by them."}, {"id": "c", "text": "A house was being built by them."}, {"id": "d", "text": "A house has been built by them."}], "correctOptionId": "b", "explanation": "Present Continuous Passive: is/am/are + being + V3."},
            {"prompt": "Change to Active: 'My watch was lost.'", "options": [{"id": "a", "text": "I lost my watch."}, {"id": "b", "text": "Someone lost my watch."}, {"id": "c", "text": "My watch is lost."}, {"id": "d", "text": "I have lost my watch."}], "correctOptionId": "a", "explanation": "Passive with unknown agent -> Active usually supplies a subject like 'I' or 'Someone'."},
            {"prompt": "Change to Passive: 'Do not insult the poor.'", "options": [{"id": "a", "text": "Let the poor not be insulted."}, {"id": "b", "text": "The poor are not insulted."}, {"id": "c", "text": "Let the poor to be not insulted."}, {"id": "d", "text": "The poor should not be insulted."}], "correctOptionId": "a", "explanation": "Imperative Negative Passive: Let + object + not + be + V3."}
        ],
        "Subject-Verb Agreement": [
            {"prompt": "Either of the two candidates ______ suitable.", "options": [{"id": "a", "text": "is"}, {"id": "b", "text": "are"}, {"id": "c", "text": "have"}, {"id": "d", "text": "were"}], "correctOptionId": "a", "explanation": "'Either' takes a singular verb."},
            {"prompt": "Bread and butter ______ his favorite breakfast.", "options": [{"id": "a", "text": "are"}, {"id": "b", "text": "were"}, {"id": "c", "text": "is"}, {"id": "d", "text": "have been"}], "correctOptionId": "c", "explanation": "Single idea (dish) takes singular verb."},
            {"prompt": "The quality of the mangoes ______ not good.", "options": [{"id": "a", "text": "were"}, {"id": "b", "text": "are"}, {"id": "c", "text": "was"}, {"id": "d", "text": "have"}], "correctOptionId": "c", "explanation": "Subject is 'quality' (singular), not 'mangoes'."},
            {"prompt": "Neither he nor his friends ______ come.", "options": [{"id": "a", "text": "has"}, {"id": "b", "text": "have"}, {"id": "c", "text": "is"}, {"id": "d", "text": "was"}], "correctOptionId": "b", "explanation": "Verb agrees with the nearest subject ('friends' - plural)."},
            {"prompt": "Fifty kilometers ______ a long distance.", "options": [{"id": "a", "text": "is"}, {"id": "b", "text": "are"}, {"id": "c", "text": "were"}, {"id": "d", "text": "have been"}], "correctOptionId": "a", "explanation": "Distances/Amounts considered as a unit take singular verb."},
            {"prompt": "Each of the boys ______ given a prize.", "options": [{"id": "a", "text": "were"}, {"id": "b", "text": "are"}, {"id": "c", "text": "was"}, {"id": "d", "text": "have"}], "correctOptionId": "c", "explanation": "'Each' takes a singular verb."},
            {"prompt": "The jury ______ divided in their opinions.", "options": [{"id": "a", "text": "was"}, {"id": "b", "text": "were"}, {"id": "c", "text": "is"}, {"id": "d", "text": "has"}], "correctOptionId": "b", "explanation": "Collective noun acting individually (divided) takes plural verb."},
            {"prompt": "Time and tide ______ for none.", "options": [{"id": "a", "text": "wait"}, {"id": "b", "text": "waits"}, {"id": "c", "text": "waited"}, {"id": "d", "text": "waiting"}], "correctOptionId": "a", "explanation": "Proverbial exception (often treated as plural)."}
        ],
        "Conditionals": [
            {"prompt": "If it rains, we ______ the match.", "options": [{"id": "a", "text": "will cancel"}, {"id": "b", "text": "would cancel"}, {"id": "c", "text": "cancelled"}, {"id": "d", "text": "cancel"}], "correctOptionId": "a", "explanation": "First Conditional: If + Present, ... will + V1."},
            {"prompt": "If I had known, I ______ you.", "options": [{"id": "a", "text": "would help"}, {"id": "b", "text": "will help"}, {"id": "c", "text": "would have helped"}, {"id": "d", "text": "helped"}], "correctOptionId": "c", "explanation": "Third Conditional: If + Past Perfect, ... would have + V3."},
            {"prompt": "If I were a bird, I ______ fly.", "options": [{"id": "a", "text": "will"}, {"id": "b", "text": "would"}, {"id": "c", "text": "can"}, {"id": "d", "text": "shall"}], "correctOptionId": "b", "explanation": "Second Conditional (Hypothetical): If + Past, ... would + V1."},
            {"prompt": "Unless you work hard, you ______ fail.", "options": [{"id": "a", "text": "will"}, {"id": "b", "text": "would"}, {"id": "c", "text": "won't"}, {"id": "d", "text": "wouldn't"}], "correctOptionId": "a", "explanation": "Unless = If not. 'If you do not work hard, you will fail.'"},
            {"prompt": "Had I seen him, I ______ him.", "options": [{"id": "a", "text": "would stop"}, {"id": "b", "text": "would have stopped"}, {"id": "c", "text": "will stop"}, {"id": "d", "text": "stopped"}], "correctOptionId": "b", "explanation": "Inversion of Third Conditional: Had + Subject + V3..."},
            {"prompt": "If water freezes, it ______ into ice.", "options": [{"id": "a", "text": "turn"}, {"id": "b", "text": "turns"}, {"id": "c", "text": "turned"}, {"id": "d", "text": "will turn"}], "correctOptionId": "b", "explanation": "Zero Conditional (Scientific Fact): If + Present, ... Present."}
        ],
        "Error Detection": [
            {"prompt": "Find the error: 'One of the boy is missing.'", "options": [{"id": "a", "text": "One of"}, {"id": "b", "text": "the boy"}, {"id": "c", "text": "is"}, {"id": "d", "text": "missing"}], "correctOptionId": "b", "explanation": "Should be 'One of the boys' (plural noun)."},
            {"prompt": "Find the error: 'He is senior than me.'", "options": [{"id": "a", "text": "He is"}, {"id": "b", "text": "senior"}, {"id": "c", "text": "than"}, {"id": "d", "text": "me"}], "correctOptionId": "c", "explanation": "Senior takes 'to', not 'than'."},
            {"prompt": "Find the error: 'She prefers coffee than tea.'", "options": [{"id": "a", "text": "She"}, {"id": "b", "text": "prefers"}, {"id": "c", "text": "coffee"}, {"id": "d", "text": "than tea"}], "correctOptionId": "d", "explanation": "Prefer takes 'to', not 'than'."},
            {"prompt": "Find the error: 'I have seen him yesterday.'", "options": [{"id": "a", "text": "I have"}, {"id": "b", "text": "seen him"}, {"id": "c", "text": "yesterday"}, {"id": "d", "text": "No error"}], "correctOptionId": "a", "explanation": "Specific past time (yesterday) requires Simple Past ('I saw'), not Present Perfect."},
            {"prompt": "Find the error: 'He is good in Mathematics.'", "options": [{"id": "a", "text": "He is"}, {"id": "b", "text": "good"}, {"id": "c", "text": "in"}, {"id": "d", "text": "Mathematics"}], "correctOptionId": "c", "explanation": "Good takes 'at', not 'in' (Good at Mathematics)."},
            {"prompt": "Find the error: 'The sceneries of Kashmir are beautiful.'", "options": [{"id": "a", "text": "The sceneries"}, {"id": "b", "text": "of Kashmir"}, {"id": "c", "text": "are"}, {"id": "d", "text": "beautiful"}], "correctOptionId": "a", "explanation": "'Scenery' is uncountable and has no plural form."},
            {"prompt": "Find the error: 'Return back the money.'", "options": [{"id": "a", "text": "Return"}, {"id": "b", "text": "back"}, {"id": "c", "text": "the money"}, {"id": "d", "text": "No error"}], "correctOptionId": "b", "explanation": "'Return' implies going back. 'Back' is redundant."}
        ]
    }

    # Get questions for the specific topic, or fallback to a mix
    selected_questions = all_questions.get(topic, [])
    
    # If topic not found or "All Topics", gather everything
    if not selected_questions or topic == "All Topics":
        for q_list in all_questions.values():
            selected_questions.extend(q_list)
    
    # Shuffle and select
    random.shuffle(selected_questions)
    
    final_questions = []
    # Cycle through if we need more questions than available
    for i in range(count):
        if not selected_questions:
            break
        base_q = selected_questions[i % len(selected_questions)]
        
        q_copy = base_q.copy()
        q_copy["id"] = str(uuid.uuid4())
        q_copy["type"] = "mcq_static"
        q_copy["topic"] = topic
        q_copy["metadata"] = {"difficulty": "mixed"}
        
        final_questions.append(q_copy)
        
    return final_questions
