import streamlit as st

st.set_page_config(page_title="Tamagotchi To-Do")

# ---------- STATE ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []
    st.session_state.started = False

# ---------- FUNCTIONS ----------
def get_progress():
    if not st.session_state.tasks:
        return 0
    completed = sum(t["done"] for t in st.session_state.tasks)
    return completed / len(st.session_state.tasks)

def get_stage(progress):
    if progress == 1:
        return 4
    elif progress >= 0.75:
        return 3
    elif progress >= 0.5:
        return 2
    elif progress >= 0.25:
        return 1
    else:
        return 0

# ---------- UI ----------
st.title("🧠 Tamagotchi To-Do")

# STEP 1: Add tasks
if not st.session_state.started:
    st.subheader("Step 1: Add your tasks")

    new_task = st.text_input("New Task")

    if st.button("Add Task"):
        if new_task.strip():
            st.session_state.tasks.append({"text": new_task, "done": False})

    for t in st.session_state.tasks:
        st.write("•", t["text"])

    if st.button("Finish & Start Day"):
        if st.session_state.tasks:
            st.session_state.started = True
        else:
            st.warning("Add at least one task!")

# STEP 2: Checklist
else:
    st.subheader("Your Goals")

    for i, task in enumerate(st.session_state.tasks):
        st.session_state.tasks[i]["done"] = st.checkbox(
            task["text"],
            value=task["done"],
            key=f"task_{i}"
        )

    progress = get_progress()
    stage = get_stage(progress)

    st.progress(progress)
    st.write(f"**{int(progress*100)}% Complete**")

    # ---------- CHARACTER (GIFS) ----------
    gifs = [
        "goodmen.gif",
        "goodmen2.gif",
        "welder.gif",
        "almosttst.gif",
        "shinny.gif"
    ]

    # 🔥 USE STREAMLIT IMAGE (MOST RELIABLE)
    st.image(gifs[stage], use_container_width=True)

    # ---------- TEST LAUNCH ----------
    if st.button("🚀 Test Launch"):
        if progress == 1:
            st.success("SUCCESS!")
            st.image("rocketbest.gif", use_container_width=True)
        else:
            st.error("Mission FAILED.")
            st.image("fail_once.gif", use_container_width=True)

# ---------- RESET ----------
if st.button("Reset All"):
    st.session_state.tasks = []
    st.session_state.started = False