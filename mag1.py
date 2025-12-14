import streamlit as st
import random

# Lista emotikonów do losowego wyboru
ILUSTRACJE = ["📦", "🎁", "🍎", "🛠️", "📘", "💡", "💰", "⚙️", "🚢", "🚚"]

def get_random_icon():
    """Wybiera losową ilustrację dla nowego towaru."""
    return random.choice(ILUSTRACJE)

def main():
    """
    Główna funkcja aplikacji Streamlit dla prostego magazynu z ilustracjami.
    """
    
    # 1. Konfiguracja strony
    st.set_page_config(
        page_title="Prosty Magazyn (Streamlit)",
        layout="centered"
    )
    
    st.title("📦 Prosty Magazyn z Ilustracjami")
    st.markdown("### Narzędzie do zarządzania nietrwałą listą towarów")
    st.warning("⚠️ **Uwaga:** Ta lista towarów **nie jest zapisywana**! Po zamknięciu/odświeżeniu aplikacji zostanie zresetowana.")
    
    # 2. Inicjalizacja listy towarów (struktura: [ilustracja, nazwa])
    if 'lista_towarow' not in st.session_state:
        st.session_state['lista_towarow'] = [
            [get_random_icon(), "Towar A - Paleta 1"], 
            [get_random_icon(), "Towar B - Karton 5"], 
            [get_random_icon(), "Towar C - Opakowanie 12"]
        ]

    # 3. Sekcja Dodawania Towaru
    st.header("➕ Dodaj Nowy Towar")
    
    with st.form(key='dodaj_towar_form'):
        nazwa_towaru = st.text_input("Nazwa Towaru i Lokalizacja (np. 'Produkt X - Regał A')", value="")
        przycisk_dodaj = st.form_submit_button("Dodaj do Magazynu")
        
        if przycisk_dodaj and nazwa_towaru:
            nowy_wpis = [get_random_icon(), nazwa_towaru]
            st.session_state['lista_towarow'].append(nowy_wpis)
            st.success(f"Dodano: {nowy_wpis[0]} **{nowy_wpis[1]}**")
        elif przycisk_dodaj and not nazwa_towaru:
            st.error("Wprowadź nazwę towaru, aby dodać go do listy.")

    st.markdown("---")

    # 4. Sekcja Stan Magazynu i Usuwanie Towaru
    st.header(f"📉 Stan Magazynu: {len(st.session_state['lista_towarow'])} Pozycji")

    if not st.session_state['lista_towarow']:
        st.info("Magazyn jest pusty.")
    else:
        towary_do_usuniecia = []
        
        # Iteracja po nowej strukturze [ilustracja, nazwa]
        for i, (ikona, towar) in enumerate(st.session_state['lista_towarow']):
            col1, col2 = st.columns([4, 1])
            
            # Wyświetlanie towaru z ilustracją
            col1.markdown(f"**{i+1}.** {ikona} **{towar}**")
            
            # Unikatowy klucz dla każdego przycisku
            if col2.button("Usuń", key=f'usun_btn_{i}'):
                towary_do_usuniecia.append(i)

        # 5. Aktualizacja listy po usunięciu
        if towary_do_usuniecia:
            # Sortujemy indeksy malejąco
            towary_do_usuniecia.sort(reverse=True)
            
            for index_do_usuniecia in towary_do_usuniecia:
                # Wpis zawiera teraz listę [ikona, nazwa]
                usuniety_wpis = st.session_state['lista_towarow'].pop(index_do_usuniecia)
                st.success(f"Usunięto: {usuniety_wpis[0]} **{usuniety_wpis[1]}**")
            
            st.rerun() # Odświeżenie aplikacji

if __name__ == "__main__":
    main()
