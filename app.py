import streamlit as st
import json
import os
import random

st.set_page_config(page_title="RAG Interview Academy", page_icon="🎓", layout="wide")

@st.cache_data
def load_content():
    with open("content.json", "r", encoding="utf-8") as f:
        return json.load(f)

data = load_content()
topics = data["topics"]
code_examples = data["code_examples"]

if "completed" not in st.session_state:
    st.session_state.completed = []
if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = topics[0]["title"]
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []
if "quiz_index" not in st.session_state:
    st.session_state.quiz_index = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answered" not in st.session_state:
    st.session_state.quiz_answered = False
if "quiz_choice" not in st.session_state:
    st.session_state.quiz_choice = None

st.markdown("""
<style>
.main-title {font-size:2.25rem;font-weight:800;color:#17365D;margin-bottom:0}
.sub-title {color:#637587;margin-top:.2rem}
.topic-card {padding:1rem;border:1px solid #d9e2ec;border-radius:12px;background:#f8fbfd}
.answer-box {padding:1rem;border-left:4px solid #2b6cb0;background:#f2f7fb;border-radius:6px}
.example-box {padding:1rem;border-left:4px solid #b7791f;background:#fffaf0;border-radius:6px}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎓 RAG Interview Academy</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Learn concepts • Explore practical examples • Practise interview answers • Test yourself</div>', unsafe_allow_html=True)
st.write("")

total_questions = sum(len(t["questions"]) for t in topics)
completed_count = len(st.session_state.completed)
c1, c2, c3 = st.columns(3)
c1.metric("Learning topics", len(topics))
c2.metric("Interview questions", total_questions)
c3.metric("Topics completed", f"{completed_count}/{len(topics)}")
st.progress(completed_count / len(topics))

with st.sidebar:
    st.header("Learning menu")
    page = st.radio("Go to", ["📚 Learn topics", "🧪 Mock interview", "💻 Code examples", "📈 My progress"])
    st.divider()
    search = st.text_input("🔎 Search topics or concepts", placeholder="e.g. reranking, embeddings...")
    filtered = []
    for t in topics:
        haystack = t["title"] + " " + t["overview"] + " " + " ".join(
            q + " " + a + " " + e for q, a, e in t["questions"]
        )
        if not search or search.lower() in haystack.lower():
            filtered.append(t)
    st.caption(f"{len(filtered)} matching topic(s)")

if page == "📚 Learn topics":
    left, right = st.columns([1, 2.25], gap="large")
    with left:
        st.subheader("14 learning modules")
        for i, topic in enumerate(filtered):
            done = topic["title"] in st.session_state.completed
            label = ("✅ " if done else "📘 ") + f"{i+1}. {topic['title']}"
            if st.button(label, key=f"topic_{topic['title']}", use_container_width=True):
                st.session_state.selected_topic = topic["title"]
                st.rerun()
        if not filtered:
            st.info("No matching topics. Try another keyword.")
    with right:
        selected = next((t for t in topics if t["title"] == st.session_state.selected_topic), None)
        if selected is None and filtered:
            selected = filtered[0]
            st.session_state.selected_topic = selected["title"]
        if selected:
            st.subheader(selected["title"])
            st.write(selected["overview"])
            st.markdown("#### 🌍 Simple real-world example")
            st.info(selected["example"])
            st.markdown("#### 🎤 Interview questions and answers")
            for idx, (question, answer, example) in enumerate(selected["questions"], start=1):
                with st.expander(f"{idx}. {question}", expanded=(idx == 1)):
                    st.markdown("**Interview-ready answer**")
                    st.markdown(answer)
                    st.markdown("**Practical example**")
                    st.success(example)
            is_done = selected["title"] in st.session_state.completed
            if is_done:
                if st.button("↩ Mark as not completed", use_container_width=False):
                    st.session_state.completed.remove(selected["title"])
                    st.rerun()
            else:
                if st.button("✅ Mark topic as completed", type="primary"):
                    st.session_state.completed.append(selected["title"])
                    st.rerun()
        elif not filtered:
            st.warning("No topics match your search.")

elif page == "🧪 Mock interview":
    st.subheader("Mock interview practice")
    st.write("Choose a topic area and answer multiple-choice questions. Each question has one best answer.")
    topic_names = ["All topics"] + [t["title"] for t in topics]
    chosen = st.selectbox("Question set", topic_names)
    if st.button("Start / Restart quiz", type="primary"):
        pool = []
        for t in topics:
            if chosen == "All topics" or t["title"] == chosen:
                for q, a, e in t["questions"]:
                    pool.append({"topic": t["title"], "question": q, "answer": a, "example": e})
        random.shuffle(pool)
        st.session_state.quiz_questions = pool[:10]
        st.session_state.quiz_index = 0
        st.session_state.quiz_score = 0
        st.session_state.quiz_answered = False
        st.session_state.quiz_choice = None
    quiz = st.session_state.quiz_questions
    if quiz:
        if st.session_state.quiz_index < len(quiz):
            item = quiz[st.session_state.quiz_index]
            st.progress((st.session_state.quiz_index + 1) / len(quiz))
            st.caption(f"Question {st.session_state.quiz_index + 1} of {len(quiz)} • {item['topic']}")
            st.markdown(f"### {item['question']}")
            # Build distractors from other questions' key concepts, keeping quiz self-contained.
            distractors = [
                "It is mainly a way to generate creative text without retrieving evidence.",
                "It stores only raw files and does not support searching.",
                "It guarantees that an LLM response is factually correct.",
            ]
            correct = item["answer"]
            options = [correct] + random.sample(distractors, 3)
            random.shuffle(options)
            if not st.session_state.quiz_answered:
                choice = st.radio("Select the best answer", options, key=f"quiz_radio_{st.session_state.quiz_index}")
                if st.button("Submit answer", type="primary"):
                    st.session_state.quiz_choice = choice
                    st.session_state.quiz_answered = True
                    if choice == correct:
                        st.session_state.quiz_score += 1
                    st.rerun()
            else:
                if st.session_state.quiz_choice == correct:
                    st.success("Correct!")
                else:
                    st.error("Not quite. Review the explanation below.")
                st.markdown("**Best answer**")
                st.write(correct)
                st.markdown("**Example**")
                st.info(item["example"])
                if st.button("Next question", type="primary"):
                    st.session_state.quiz_index += 1
                    st.session_state.quiz_answered = False
                    st.session_state.quiz_choice = None
                    st.rerun()
        else:
            st.balloons()
            st.success(f"Quiz complete! Your score: {st.session_state.quiz_score}/{len(quiz)}")
            if st.button("Take another quiz"):
                st.session_state.quiz_questions = []
                st.rerun()
    else:
        st.info("Select a topic set and click Start / Restart quiz to begin.")

elif page == "💻 Code examples":
    st.subheader("Practical code examples")
    st.write("Runnable starting points for common RAG building blocks. Add your model credentials and infrastructure configuration before using service integrations.")
    selected_code = st.selectbox("Choose an example", list(code_examples.keys()))
    st.code(code_examples[selected_code], language="python")
    st.download_button("Download this code", code_examples[selected_code], file_name="rag_example.py", mime="text/x-python")
    st.caption("Note: Redis search example is an architecture pattern; configure the Redis Stack index and vector schema for your environment.")

elif page == "📈 My progress":
    st.subheader("Your learning progress")
    st.write(f"**{completed_count} of {len(topics)} topics completed**")
    st.progress(completed_count / len(topics))
    for topic in topics:
        done = topic["title"] in st.session_state.completed
        col1, col2 = st.columns([5, 1])
        col1.write(("✅ " if done else "⬜ ") + topic["title"])
        if done:
            col2.caption("Completed")
    if st.button("Reset progress"):
        st.session_state.completed = []
        st.rerun()

st.divider()
st.caption("RAG Interview Academy • Use the explanations as a foundation and practise answering in your own words.")
