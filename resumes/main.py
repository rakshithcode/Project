import os
import re
import pandas as pd
from PyPDF2 import PdfReader
import docx

# Folder path
folder_path = "."

data = []

# Function to extract text from PDF
def extract_pdf(file_path):
    text = ""
    reader = PdfReader(file_path)
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

# Function to extract text from DOCX
def extract_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

# Loop through all resumes
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)
    
    text = ""
    
    if file.endswith(".pdf"):
        text = extract_pdf(file_path)
    elif file.endswith(".docx"):
        text = extract_docx(file_path)
    else:
        continue

    # Clean text
    clean_text = re.sub(r'\W+', ' ', text).lower()

    # Extract email
    email = re.findall(r'\S+@\S+', text)
    email = email[0] if email else ""

    # Extract phone
    phone = re.findall(r'\d{10}', text)
    phone = phone[0] if phone else ""

    # Basic skill keywords
    skills_list = ["python", "java", "sql", "machine learning", "data science", "c++"]
    skills_found = [skill for skill in skills_list if skill in clean_text]

    data.append({
        "file_name": file,
        "email": email,
        "phone": phone,
        "skills": ", ".join(skills_found),
        "text": clean_text
    })

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("parsed_resumes.csv", index=False)

print("✅ Done! CSV created: parsed_resumes.csv")