import streamlit as st

st.set_page_config(page_title="To Do List", page_icon="📝")

st.title("📝 My To-Do List")

# -------- Session Storage --------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# -------- Add Task --------
new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip() != "":
        st.session_state.tasks.append({"task": new_task, "done": False})
    else:
        st.warning("Task cannot be empty")

# -------- Display Tasks --------
st.subheader("Your Tasks")

for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([0.8, 0.2])

    with col1:
        done = st.checkbox(task["task"], value=task["done"], key=i)
        st.session_state.tasks[i]["done"] = done

    with col2:
        if st.button("Delete", key=f"del{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

# -------- Clear All --------
if st.button("Clear All Tasks"):
    st.session_state.tasks = []