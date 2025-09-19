from googletrans import Translator

translator = Translator()

def chatbot_response(message: str, language: str = "en") -> str:
    """
    Basic chatbot simulation with translation support.
    """
    translated_msg = translator.translate(message, src=language, dest="en").text.lower()

    if "resume" in translated_msg:
        reply = "You can upload your resume and I will analyze it for skills and improvements."
    elif "job" in translated_msg:
        reply = "I can recommend jobs based on your skills and career goals."
    elif "hello" in translated_msg:
        reply = "Hello! How can I assist you today?"
    else:
        reply = "I am your AI career assistant. Please ask me about resumes, jobs, or skills."


    return translator.translate(reply, src="en", dest=language).text


def recommend_career_path(skills: list[str], interests: list[str]) -> list[str]:
    """
    Mock AI career path recommender.
    """
    if "python" in skills:
        return ["Software Developer", "Data Analyst", "AI Engineer"]
    if "communication" in skills and "management" in interests:
        return ["Project Manager", "Business Analyst"]
    return ["General IT Support", "Trainee Engineer"]


def mock_interview_response(question: str, answer: str) -> str:
    """
    Simulate interview feedback.
    """
    feedback = []
    if len(answer.split()) < 5:
        feedback.append("Try to give more detailed answers.")
    if "team" in answer.lower():
        feedback.append("Good mention of teamwork skills.")
    if "problem" in question.lower() and "solution" in answer.lower():
        feedback.append("Great, you addressed the problem-solving aspect.")
    if not feedback:
        feedback.append("Answer is okay, but you can add more examples.")

    return " ".join(feedback)
