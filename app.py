import streamlit as st
from content_generator import model, prompt, parser

st.set_page_config(
    page_title="AI Content Generator",
    page_icon="🎬",
    layout="wide",
)

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
    max-width:95%;
}

.stButton>button{
    width:100%;
    height:50px;
    border-radius:12px;
    font-size:18px;
    font-weight:bold;
}

.output-box{
    height:80vh;
    overflow-y:auto;
    padding:20px;
    border:1px solid #ddd;
    border-radius:15px;
    background:#fafafa;
}

.title{
    font-size:30px;
    font-weight:700;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🎬 AI Content Generator</div>", unsafe_allow_html=True)

left, right = st.columns([1, 1.3], gap="large")

# ---------------- Left Column ---------------- #

with left:

    st.subheader("📥 Content Details")

    title = st.text_input(
        "Title",
        placeholder="Enter your content title..."
    )

    platform = st.selectbox(
        "Platform",
        [
            "YouTube",
            "LinkedIn",
            "Instagram",
            "TikTok",
            "Facebook",
            "X (Twitter)",
            "Blog",
        ],
    )

    category = st.selectbox(
        "Content Category",
        [
            "Technology",
            "Education",
            "Finance",
            "Gaming",
            "Business",
            "Lifestyle",
            "Travel",
            "Health",
            "News",
            "Entertainment",
            "Other",
        ],
    )

    audience = st.text_input(
        "Target Audience",
        placeholder="Students, Developers, Entrepreneurs..."
    )

    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Friendly",
            "Casual",
            "Luxury",
            "Educational",
            "Motivational",
            "Funny",
        ],
    )

    language = st.selectbox(
        "Language",
        [
            "English",
            "Urdu",
            "Hindi",
            "Arabic",
            "Spanish",
            "French",
        ],
    )

    generate = st.button(
        "🚀 Generate Content",
        use_container_width=True
    )

# ---------------- Right Column ---------------- #

with right:

    st.subheader("📄 Generated Content")

    output = st.container(height=700)

    with output:

        if generate:

            with st.spinner("Generating Content..."):

                final_prompt = prompt.invoke(
                    {
                        "title": title,
                        "platform": platform,
                        "category": category,
                        "audience": audience,
                        "tone": tone,
                        "language": language,
                        "format_instruction": parser.get_format_instructions(),
                    }
                )

                response = model.invoke(final_prompt)

                data = parser.parse(response.content[0]["text"])

            st.success("Content Generated Successfully!")

            with st.container(border=True):
                st.subheader("📌 Short Description")
                st.write(data.Short_Description)

            with st.container(border=True):
                st.subheader("📝 Long Description")
                st.write(data.Long_Description)

            with st.container(border=True):
                st.subheader("🔑 Relevant Keywords")
                st.write(", ".join(data.Relevant_keywords))

            with st.container(border=True):
                st.subheader("🏷 SEO Tags")
                st.write(data.SEO_Tags)

            with st.container(border=True):
                st.subheader("🎥 Video Category")
                st.write(", ".join(data.Video_Category))

            with st.container(border=True):
                st.subheader("🖼 Suggested Thumbnail Text")
                st.write(data.Suggested_Thumbnail_Text)

            with st.container(border=True):
                st.subheader("📢 Call To Action")
                st.write(data.Call_To_Action)

            with st.container(border=True):
                st.subheader("💡 Alternative Titles")

                for item in data.Alternative_Titles:
                    st.write(f"• {item}")

            with st.container(border=True):
                st.subheader("📈 Tips to Improve Discoverability")
                st.write(data.Tips_to_Improve_Discoverability)

        else:
            st.info("👈 Fill in the details on the left and click **Generate Content**.")