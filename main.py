import streamlit as st
from router import classify_intent # safe_router
from faq import ingest_faq_data, faq_chain
from pathlib import Path
from sql import sql_chain

# Load FAQ data
faqs_path = Path(__file__).parent / "resources" / "faq_data.csv"
ingest_faq_data(faqs_path)


# Main logic
def ask(query):
    route_obj = classify_intent(query)
    route = route_obj.lower()

    print("ROUTE:", route)

    if route == 'faq':
        return faq_chain(query)
    elif route == 'sql':
        return sql_chain(query)
    #
    # elif route == 'order':
    #     return "📦 Order tracking coming soon!"

    elif route == 'fallback':
        return "❌ Sorry, I didn't understand your query."

# UI
st.title('🛍️ Hi Gaurang how can i help you ')

query = st.chat_input("Write your query...")

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

# Show chat history
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

# New query
if query:
    with st.chat_message("user"):
        st.markdown(query)
    st.session_state.messages.append({'role': 'user', 'content': query})

    response = ask(query)

    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({'role': 'assistant', 'content': response})