import streamlit as st
from utils import extract_text_from_pdf, extract_skills
from career_mapper import recommend_career, get_required_skills

st.set_page_config(page_title="AI Career Counselor", page_icon="<3", layout="centered")

st.markdown("""
    <style>
    .main {
        background:url(https://t4.ftcdn.net/jpg/13/04/08/39/240_F_1304083984_XIpO5JSByrMpsqzWa3f3ZKur1hVtxYQB.jpg);
        height: 200px;
        padding: 2rem;
        border-radius: 15px;
        font-family: 'Segoe UI', sans-serif;
    }
    .highlight {
        font-weight: bold;
        color: #2E86C1;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main'>", unsafe_allow_html=True)

st.title("AI Career Counselor")
st.subheader("Upload your resume and get career recommendations")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

if uploaded_file:
    with st.spinner("Analyzing your resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)
        skills = extract_skills(resume_text)
        recommendations = recommend_career(skills)

    st.success("✅ Analysis complete!")


    st.markdown("###  <span class='highlight'>Extracted Skills</span>", unsafe_allow_html=True)
    if skills:
        st.write(", ".join([skill.title() for skill in skills]))
    else:
        st.write("Sorry But no relevant skills found. You should check you Resume formatting.")

    st.markdown("### <span class='highlight'>Top Career Matches</span>", unsafe_allow_html=True)
    for career, score in recommendations[:3]:
        percent = int(score * 100)
        st.progress(percent)
        st.markdown(f"**{career}** — {percent}% match")

    st.markdown("---")
    st.markdown("### <span class='highlight'>Explore a Career Path</span>", unsafe_allow_html=True)
    selected_career = st.selectbox("Choose a career to explore:", list(dict(recommendations).keys()))

    if selected_career:
        required_skills = get_required_skills(selected_career)
        st.markdown(f"**Required Skills for {selected_career}:**")
        st.write(", ".join([s.title() for s in required_skills]))

        st.markdown(f"**How to Pursue {selected_career}:**")
        st.info(f"""
        - Learn skills: {', '.join([s.title() for s in required_skills])}
        - Take online courses (Coursera, Udemy, YouTube)
        - Build projects and share them on GitHub
        - Join communities and network on LinkedIn
        - Create a strong resume focused on {selected_career}
        """)
else:
    st.info("Upload your resume to get started!")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("🔧 Built using Python, Streamlit, spaCy | By Taniya Tandon ")
