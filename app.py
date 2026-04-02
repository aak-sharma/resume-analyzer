import streamlit as st
import PyPDF2

# Function to extract text from PDF
def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + " "

    # Clean text (VERY IMPORTANT)
    text = text.replace("\n", " ").lower()
    return text


# Resume Analysis Function
def analyze_resume(text):
    keywords = {
        "python": 5,
        "machine learning": 5,
        "data analysis": 4,
        "sql": 3,
        "communication": 2,
        "projects": 3
    }

    score = 0
    found_skills = []

    for skill, weight in keywords.items():
        # Improved matching
        if skill in text or skill.replace(" ", "") in text:
            score += weight
            found_skills.append(skill.title())

    total_score = sum(keywords.values())
    ats_score = (score / total_score) * 100

    missing = [k.title() for k in keywords if k.title() not in found_skills]

    return ats_score, found_skills, missing


# ------------------ UI ------------------ #
st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    text = extract_text(uploaded_file)

    # Debug (remove later if not needed)
    # st.write(text)

    ats_score, found, missing = analyze_resume(text)

    st.subheader("📊 ATS Score")
    st.write(f"{ats_score:.2f}%")

    st.subheader("✅ Skills Found")
    if found:
        st.write(found)
    else:
        st.warning("No matching skills found. Try improving your resume keywords.")

    st.subheader("❌ Missing Skills")
    st.write(missing)