import streamlit as st

st.set_page_config(page_title="Personal Portfolio Library")

if "works" not in st.session_state:
    st.session_state.works = []

works = st.session_state.works


def add_work(name, date, category):
    work = {
        "name": name,
        "date": date,
        "category": category
    }
    works.append(work)


def search_name(name):
    return [
        work for work in works
        if work["name"].lower() == name.lower()
    ]


def search_category(category):
    return [
        work for work in works
        if work["category"].lower() == category.lower()
    ]


def display_works():
    return works


st.title("Personal Portfolio Library")
st.write("Manage and organize your personal works.")

tab1, tab2, tab3, tab4 = st.tabs([
    "Add Work",
    "Search by Name",
    "Search by Category",
    "Display All Works"
])

with tab1:
    st.subheader("Add a New Work")

    with st.form("add_form"):
        name = st.text_input("Work Name")
        date = st.text_input("Date")
        category = st.text_input("Category")

        submitted = st.form_submit_button("Add Work")

        if submitted:
            if name and date and category:
                add_work(name, date, category)
                st.success("Work added successfully!")
            else:
                st.warning("Please fill in all fields.")

with tab2:
    st.subheader("Search by Name")
    name_search = st.text_input("Enter work name")

    if st.button("Search Name"):
        results = search_name(name_search)

        if results:
            for work in results:
                st.write("Name:", work["name"])
                st.write("Date:", work["date"])
                st.write("Category:", work["category"])
        else:
            st.warning("Work not found.")

with tab3:
    st.subheader("Search by Category")
    category_search = st.text_input("Enter category")

    if st.button("Search Category"):
        results = search_category(category_search)

        if results:
            for work in results:
                st.write("Name:", work["name"])
                st.write("Date:", work["date"])
                st.write("Category:", work["category"])
                st.divider()
        else:
            st.warning("No works found in this category.")

with tab4:
    st.subheader("All Saved Works")
    all_works = display_works()

    if all_works:
        for work in all_works:
            st.write("Name:", work["name"])
            st.write("Date:", work["date"])
            st.write("Category:", work["category"])
            st.divider()
    else:
        st.info("No works saved.")
