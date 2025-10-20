import fitz 
import os 
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
os.environ["GEMINI_API_KEY"]=GEMINI_API_KEY

def extract_text_from_pdf(uploaded_file):
     
    text=""
    doc= fitz.open(stream=uploaded_file.read(),filetype="pdf")
    for page in doc:
        text+=page.get_text()
    return text 

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def ask_gemini(prompt: str) -> str:

    model = genai.GenerativeModel("gemini-2.5-flash")  # You can also use "gemini-1.5-pro"
    response = model.generate_content(prompt)
    return response.text.strip()



    