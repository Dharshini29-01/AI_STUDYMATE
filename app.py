
import streamlit as st
import pymupdf
import hashlib

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI StudyMate")
st.caption("Your Personal AI Learning Companion")

st.info(
    "Frontend Prototype | PDF extraction works. "
    "AI learning features use sample data."
)

# SESSION STATE

defaults = {
    "pages": [],
    "messages": [],
    "score": None,
    "weak_topics": [],
    "file_id": None,
    "show_summary": False,
    "show_viva": False,
    "show_exam": False,
    "show_quiz": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# SIDEBAR

with st.sidebar:

    st.header("📚 Study Material")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    file_id = (
        hashlib.sha256(uploaded_file.getvalue()).hexdigest()
        if uploaded_file else None
    )

    if st.session_state.file_id != file_id:
        st.session_state.file_id = file_id

        for key, value in defaults.items():
            if key != "file_id":
                st.session_state[key] = value

    if uploaded_file:

        st.success("Uploaded: " + uploaded_file.name)

        if st.button("Process PDF"):

            try:
                with pymupdf.open(
                    stream=uploaded_file.getvalue(),
                    filetype="pdf"
                ) as doc:

                    st.session_state.pages = [
                        page.get_text() for page in doc
                    ]

                if any(
                    p.strip() for p in st.session_state.pages
                ):
                    st.success("PDF processed successfully!")
                else:
                    st.warning("No readable text found.")

            except Exception:
                st.session_state.pages = []
                st.error("Unable to process PDF.")

    st.metric(
        "Total Pages",
        len(st.session_state.pages)
    )

    st.divider()

    st.header("⚙️ Learning Preferences")

    language = st.selectbox(
        "Language",
        ["English", "Tamil", "Tanglish"]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    st.divider()

    st.caption("Developed by Dharshini P.")
    st.caption("DevNest Gen AI Internship")


# MULTILINGUAL SAMPLE CONTENT

summaries = {

    "English": (
        "Artificial Intelligence is a technology "
        "that helps computers perform intelligent tasks. "
        "It is used in education, healthcare and automation."
    ),

    "Tamil": (
        "செயற்கை நுண்ணறிவு என்பது கணினிகள் "
        "அறிவார்ந்த செயல்களைச் செய்ய உதவும் தொழில்நுட்பமாகும். "
        "இது கல்வி, மருத்துவம் மற்றும் தானியங்கித் "
        "தொழில்நுட்பங்களில் பயன்படுகிறது."
    ),

    "Tanglish": (
        "Artificial Intelligence na computers "
        "intelligent ah work panna help pandra technology. "
        "Ithu education, healthcare and automation la use aaguthu."
    )
}

chat_replies = {

    "English": (
        "Your question has been received. "
        "PDF-based AI answers will be available "
        "after backend integration."
    ),

    "Tamil": (
        "உங்கள் கேள்வி பெறப்பட்டது. "
        "பின்புற அமைப்பு இணைக்கப்பட்ட பிறகு "
        "PDF அடிப்படையிலான பதில்கள் கிடைக்கும்."
    ),

    "Tanglish": (
        "Unga question receive aagiduchu. "
        "Backend connect pannathuku apram "
        "PDF la irunthu actual answer kidaikkum."
    )
}

upload_messages = {
    "English": "Please upload and process a PDF first.",
    "Tamil": "முதலில் PDF கோப்பைப் பதிவேற்றி செயலாக்கவும்.",
    "Tanglish": "First PDF upload panni process pannunga."
}


# MAIN TABS

chat, summary, quiz, progress, exam, viva = st.tabs([

    "💬 Chat Q&A",
    "📝 Summary",
    "🧩 Quiz",
    "📊 Progress",
    "🎯 Exam Mode",
    "🎤 Viva Mode"

])


# CHAT Q&A

with chat:

    st.header("Ask Your StudyMate")

    st.caption("Ask questions from your uploaded PDF.")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your question...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        if not any(
            p.strip() for p in st.session_state.pages
        ):
            answer = upload_messages[language]

        else:
            answer = chat_replies[language]

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    st.subheader("📖 Source Reference")

    with st.container(border=True):

        st.write(
            "Source File:",
            uploaded_file.name
            if uploaded_file else "Not uploaded"
        )

        st.write("Source Page: Not available yet")

        st.caption(
            "Verified source pages will appear "
            "after backend integration."
        )

    if st.session_state.pages:

        with st.expander("View Extracted PDF Text"):

            for number, text in enumerate(
                st.session_state.pages,
                start=1
            ):

                st.subheader(f"Page {number}")
                st.write(text)


# SUMMARY TAB

with summary:

    st.header("📝 Generate Study Summary")

    summary_type = st.selectbox(
        "Summary Type",
        [
            "Short Summary",
            "Detailed Summary",
            "Important Points"
        ]
    )

    if st.button("Generate Summary"):

        if not any(
            p.strip() for p in st.session_state.pages
        ):
            st.warning(upload_messages[language])

        else:
            st.session_state.show_summary = True

    if st.session_state.show_summary:

        st.info("Sample summary — not generated from PDF.")

        st.write("Language:", language)
        st.write("Difficulty:", difficulty)
        st.write("Summary Type:", summary_type)

        sample_summary = summaries[language]

        st.write(sample_summary)

        st.download_button(
            "⬇️ Download Study Notes",
            sample_summary,
            file_name="Study_Notes.txt"
        )


# QUIZ TAB

with quiz:

    st.header("🧩 Test Your Knowledge")

    st.caption("Sample MCQ questions")

    if st.button("Generate Quiz"):
        st.session_state.show_quiz = True

    if st.session_state.show_quiz:

        with st.form("quiz_form"):

            q1 = st.radio(
                "1. What does AI stand for?",
                [
                    "Artificial Intelligence",
                    "Automatic Internet",
                    "Advanced Information"
                ],
                index=None
            )

            q2 = st.radio(
                "2. Which language is used in this project?",
                ["HTML", "Python", "CSS"],
                index=None
            )

            q3 = st.radio(
                "3. Which tool extracts PDF text?",
                ["SQLite", "GitHub", "PyMuPDF"],
                index=None
            )

            submitted = st.form_submit_button(
                "Submit Quiz"
            )

        if submitted:

            if None in [q1, q2, q3]:

                st.warning("Please answer all questions.")

            else:

                score = 0
                weak_topics = []

                if q1 == "Artificial Intelligence":
                    score += 1
                else:
                    weak_topics.append("AI Basics")

                if q2 == "Python":
                    score += 1
                else:
                    weak_topics.append("Programming")

                if q3 == "PyMuPDF":
                    score += 1
                else:
                    weak_topics.append("PDF Processing")

                st.session_state.score = score
                st.session_state.weak_topics = weak_topics

        if st.session_state.score is not None:

            score = st.session_state.score

            st.success(f"Your Score: {score}/3")

            st.progress(score / 3)

            if score == 3:
                st.balloons()

            with st.expander("View Correct Answers"):

                st.write("1. Artificial Intelligence")
                st.write("2. Python")
                st.write("3. PyMuPDF")


# PROGRESS DASHBOARD

with progress:

    st.header("📊 Learning Progress Dashboard")

    score = st.session_state.score

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "PDF Pages",
        len(st.session_state.pages)
    )

    col2.metric(
        "Quiz Score",
        f"{score}/3"
        if score is not None else "Not attempted"
    )

    col3.metric(
        "Accuracy",
        f"{score / 3 * 100:.0f}%"
        if score is not None else "N/A"
    )

    st.subheader("📚 Sample Quiz Topics")

    st.write("• Artificial Intelligence")
    st.write("• Python Programming")
    st.write("• PDF Processing")

    st.subheader("⚠️ Weak Areas")

    if score is None:

        st.info("Complete the quiz to identify weak topics.")

    elif st.session_state.weak_topics:

        for topic in st.session_state.weak_topics:

            st.warning(topic)

    else:

        st.success("Excellent! All answers are correct.")

    if score is not None:

        st.subheader("Performance Analysis")

        st.write(f"Correct Answers: {score}")
        st.progress(score / 3)

        st.write(f"Incorrect Answers: {3 - score}")
        st.progress((3 - score) / 3)

    st.caption("Scores are stored for the current session only.")


# EXAM MODE

with exam:

    st.header("🎯 Smart Exam Preparation")

    marks = st.radio(
        "Select Answer Format",
        ["2 Marks", "5 Marks", "16 Marks"],
        horizontal=True
    )

    topic = st.text_input("Enter your exam topic")

    exam_formats = {

        "English": {
            "2 Marks": "Definition and key point.",
            "5 Marks": "Definition, explanation and example.",
            "16 Marks": (
                "Introduction, working principle, diagram, "
                "advantages, applications and conclusion."
            )
        },

        "Tamil": {
            "2 Marks": "வரையறை மற்றும் முக்கியக் கருத்து.",
            "5 Marks": "வரையறை, விளக்கம் மற்றும் உதாரணம்.",
            "16 Marks": (
                "அறிமுகம், செயல்படும் விதம், வரைபடம், "
                "நன்மைகள், பயன்பாடுகள் மற்றும் முடிவுரை."
            )
        },

        "Tanglish": {
            "2 Marks": "Short definition and main point.",
            "5 Marks": "Definition, simple explanation and example.",
            "16 Marks": (
                "Introduction, epdi work aagum, diagram, "
                "advantages, applications and conclusion."
            )
        }
    }

    if st.button("Generate Exam Answer"):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            st.session_state.show_exam = True

    if st.session_state.show_exam and topic.strip():

        st.info("Demo answer structure — AI generation pending.")

        st.write("Topic:", topic)
        st.write("Marks:", marks)
        st.write("Language:", language)
        st.write("Difficulty:", difficulty)

        st.success(exam_formats[language][marks])


# VIVA MODE

with viva:

    st.header("🎤 Viva Preparation")

    st.caption("Sample viva questions and answers.")

    viva_data = {

        "English": [

            (
                "What is Artificial Intelligence?",
                "AI helps machines perform intelligent tasks."
            ),

            (
                "What is RAG?",
                "Retrieval Augmented Generation."
            ),

            (
                "What is Streamlit?",
                "A Python framework for web applications."
            ),

            (
                "What is PyMuPDF?",
                "A Python library for extracting PDF content."
            )

        ],

        "Tamil": [

            (
                "செயற்கை நுண்ணறிவு என்றால் என்ன?",
                "இயந்திரங்கள் அறிவார்ந்த செயல்களைச் செய்ய உதவும் தொழில்நுட்பம்."
            ),

            (
                "RAG என்றால் என்ன?",
                "தகவல்களைத் தேடி அதன் அடிப்படையில் பதில் உருவாக்கும் முறை."
            ),

            (
                "Streamlit என்றால் என்ன?",
                "இணைய செயலிகளை உருவாக்க உதவும் Python கட்டமைப்பு."
            ),

            (
                "PyMuPDF என்றால் என்ன?",
                "PDF கோப்பிலிருந்து தகவல்களைப் பிரித்தெடுக்க உதவும் Python நூலகம்."
            )

        ],

        "Tanglish": [

            (
                "AI na enna?",
                "Machines intelligent ah work panna help pandra technology."
            ),

            (
                "RAG na enna?",
                "Relevant information search panni answer generate pandra method."
            ),

            (
                "Streamlit na enna?",
                "Python use panni web application create pandra framework."
            ),

            (
                "PyMuPDF na enna?",
                "PDF la irukura text extract panna use pandra Python library."
            )

        ]

    }

    if st.button("Generate Viva Questions"):

        st.session_state.show_viva = True

    if st.session_state.show_viva:

        for number, (question, answer) in enumerate(
            viva_data[language],
            start=1
        ):

            with st.expander(f"{number}. {question}"):

                st.write(answer)


# FOOTER

st.divider()

st.caption(
    "AI StudyMate | Learn • Practice • Improve"
)

st.caption(
    "Developed by Dharshini P. | DevNest Gen AI Internship"
)
