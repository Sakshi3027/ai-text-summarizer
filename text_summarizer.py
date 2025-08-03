import os
from openai import OpenAI
from dotenv import load_dotenv
import PyPDF2
from typing import Union

# Initialize OpenAI client
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def read_pdf(file_path: str) -> str:
    """Extract text from a PDF file"""
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            return "".join(page.extract_text() or "" for page in reader.pages)
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def summarize_text(input_data: Union[str, bytes], is_pdf: bool = False, max_points: int = 3) -> str:
    """Summarize text or PDF content into bullet points."""
    try:
        text = read_pdf(input_data) if is_pdf else input_data
        if not text.strip():
            return "Error: Empty input provided."

        prompt = f"Summarize this text in {max_points} concise bullet points:\n\n{text}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error during summarization: {str(e)}"

if __name__ == "__main__":
    # Example: Text input
    article = """
Artificial Intelligence (AI) has become one of the most transformative forces of the 21st century. 
Its applications span across various industries, from healthcare and finance to manufacturing and education. 
By automating routine tasks, enhancing decision-making through data analysis, and even driving autonomous vehicles, 
AI is revolutionizing the way we live and work. However, it also raises ethical concerns around privacy, bias, and job displacement.
"""
    print("Text Summary:")
    print(summarize_text(article, max_points=3))

    # Example: PDF input
    # pdf_path = "sample.pdf"
    # print("\nPDF Summary:")
    # print(summarize_text(pdf_path, is_pdf=True))