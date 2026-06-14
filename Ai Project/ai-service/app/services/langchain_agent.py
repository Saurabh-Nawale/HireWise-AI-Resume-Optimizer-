import os
from dotenv import load_dotenv
from langchain.chat_models import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Load environment variables (like GEMINI_API_KEY) from .env file
load_dotenv()

# We retrieve the API key from the environment
api_key = os.getenv("GEMINI_API_KEY")

def get_llm():
    """Helper to initialize the Gemini model."""
    if not api_key or api_key == "your_api_key_here":
        # Fallback to mock behavior if no real API key is provided yet
        return None
        
    return ChatGoogleGenerativeAI(
        model="gemini-pro", 
        google_api_key=api_key,
        temperature=0.2
    )

def analyze_gap(resume_text: str, job_description: str) -> dict:
    """
    Uses Google Gemini to compare the resume text against the job description.
    """
    llm = get_llm()
    
    if not llm:
        print("WARNING: GEMINI_API_KEY not found. Returning mocked gap analysis.")
        return {
            "missing_skills": ["Docker", "AWS"],
            "found_skills": ["React", "Python"],
            "initial_message": "Hello! I've analyzed your resume and the job description. I noticed the job requires Docker and AWS, but I didn't see them on your resume. Have you worked with these technologies?"
        }

    # 1. Define what we want Gemini to do
    prompt_template = """
    You are an expert tech recruiter and ATS system.
    Please analyze the following Resume and Job Description.
    Find the missing skills that are in the job description but NOT in the resume.
    
    Resume: {resume}
    
    Job Description: {job_desc}
    
    Return your analysis as a comma-separated list of missing skills. If there are no missing skills, return 'None'.
    """
    
    prompt = PromptTemplate(
        input_variables=["resume", "job_desc"], 
        template=prompt_template
    )
    
    # 2. Ask Gemini to perform the analysis
    chain = LLMChain(llm=llm, prompt=prompt)
    missing_skills_string = chain.run({"resume": resume_text, "job_desc": job_description})
    
    if missing_skills_string.strip().lower() == 'none':
        missing_skills_list = []
        initial_message = "Great news! Your resume seems to match all the core requirements of the job description. Is there any specific section you'd like to emphasize?"
    else:
        missing_skills_list = [skill.strip() for skill in missing_skills_string.split(",")]
        skills_formatted = ", ".join(missing_skills_list)
        initial_message = f"Hello! I analyzed your resume. I noticed the job requires {skills_formatted}, but I didn't see them clearly highlighted on your resume. Have you worked with these?"
    
    # 3. Return the result to the API endpoint
    return {
        "missing_skills": missing_skills_list,
        "initial_message": initial_message
    }

def ask_question(user_message: str, chat_history: list) -> str:
    """
    Conversational agent to ask follow up questions using Gemini.
    """
    llm = get_llm()
    
    if not llm:
        return "Great! I've updated your skills section with Docker and AWS. Generating your optimized resume now... (Mocked Response)"

    # Basic conversational logic (In a full implementation, you would use Langchain Memory)
    prompt_template = """
    You are a career assistant helping a user optimize their resume. 
    The user just said: {user_msg}
    
    Please provide a brief, encouraging response and let them know you are updating their resume.
    """
    prompt = PromptTemplate(input_variables=["user_msg"], template=prompt_template)
    chain = LLMChain(llm=llm, prompt=prompt)
    
    return chain.run({"user_msg": user_message})
