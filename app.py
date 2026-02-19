import streamlit as st
from pollo_engine import PolloGPT

# Configurazione Pagina
st.set_page_config(page_title="PolloGPT - Brawl Stars Assistant", page_icon="🐥")

st.title("🐥 PolloGPT")
st.subheader("L'assistente più croccante di Brawl Stars")

# Sidebar per la configurazione
with st.sidebar:
    st.image("https://img.icons8.com/plasticine/200/chicken.png") # Un'icona di pollo
    api_key = st.text_input("Inserisci la tua OpenAI API Key", type="password")
    st.info("PolloGPT analizza il meta di Brawl Stars per farti vincere ogni partita!")

# Inizializzazione IA
if api_key:
    bot = PolloGPT(api_key)

    # Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Visualizza messaggi precedenti
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Input utente
    if prompt := st.chat_input("Chiedi un consiglio (es: Come countero Edgar?)"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = bot.get_response(prompt)
            st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.warning("Per favore, inserisci la tua API Key nella barra laterale per iniziare a pio-pio-chattare!")