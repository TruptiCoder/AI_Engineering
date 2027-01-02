import requests
import streamlit as st

API = "http://127.0.0.1:8000"
st.set_page_config(page_title="Student Register", layout="wide")
st.title("Student register")


def call(method, path, **kwargs):
    """Call the API. Returns (data, error_message)."""
    try:
        r = requests.request(method, API + path, timeout=5, **kwargs)
        body = r.json()
    except (requests.RequestException, ValueError):
        return None, "Could not get a valid reply from the API. Check the FastAPI terminal."
    if r.ok:
        return body, None
    detail = body.get("detail", "Request failed")
    if isinstance(detail, list):  # validation errors (422)
        detail = "; ".join(f"{e['loc'][-1]}: {e['msg']}" for e in detail)
    return None, detail


def show(data):
    if isinstance(data, dict):
        data = [{"id": i, **s} for i, s in data.items()]
    st.dataframe(data, hide_index=True, use_container_width=True)


def finish(data, error):
    if error:
        st.error(error)
    else:
        st.success(data["message"])


browse, find, add, edit, delete = st.tabs(["Browse", "Find", "Add", "Edit", "Delete"])

with browse:
    view = st.radio("View", ["Pages", "Filter by course", "Sort"], horizontal=True)
    if view == "Pages":
        c1, c2 = st.columns(2)
        page = c1.number_input("Page", min_value=1, value=1)
        limit = c2.number_input("Per page", 1, 100, 5)
        data, error = call("GET", "/paginate", params={"page": page, "limit": limit})
        if data:
            st.caption(f"{data['total_students']} students, {data['total_pages']} pages")
            data = data["data"]
    elif view == "Filter by course":
        course = st.text_input("Course (blank shows all)")
        data, error = call("GET", "/filter", params={"course": course})
    else:
        c1, c2 = st.columns(2)
        by = c1.selectbox("Sort by", ["marks", "age", "name"])
        order = c2.selectbox("Order", ["asc", "desc"])
        data, error = call("GET", "/sort", params={"sort_by": by, "order": order})
    if error:
        st.warning(error)
    else:
        show(data)

with find:
    sid = st.text_input("Student ID", key="find")
    if sid:
        data, error = call("GET", f"/students/{sid}")
        if error:
            st.error(error)
        else:
            show({sid: data})

with add:
    with st.form("add"):
        body = {
            "id": st.text_input("ID"),
            "name": st.text_input("Name"),
            "age": st.number_input("Age", 0, 100, 20),
            "email": st.text_input("Email"),
            "course": st.text_input("Course"),
            "marks": st.number_input("Marks", 0, 100, 50),
        }
        if st.form_submit_button("Add student"):
            if not body["id"].strip():
                st.error("Enter an ID.")
            else:
                finish(*call("POST", "/create", json=body))

with edit:
    sid = st.text_input("Student ID", key="edit")
    if sid:
        old, error = call("GET", f"/students/{sid}")
        if error:
            st.error(error)
        else:
            with st.form(f"edit-{sid}"):
                body = {
                    "name": st.text_input("Name", old["name"]),
                    "age": st.number_input("Age", 0, 100, old["age"]),
                    "email": st.text_input("Email", old["email"]),
                    "course": st.text_input("Course", old["course"]),
                    "marks": st.number_input("Marks", 0, 100, old["marks"]),
                }
                if st.form_submit_button("Save changes"):
                    finish(*call("PUT", f"/update/{sid}", json=body))

with delete:
    sid = st.text_input("Student ID", key="delete")
    sure = st.checkbox("I want to permanently delete this student")
    if st.button("Delete student", disabled=not (sid and sure)):
        finish(*call("DELETE", f"/delete/{sid}"))
