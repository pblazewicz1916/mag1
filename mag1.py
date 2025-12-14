import streamlit as st

def main():
    """
    Główna funkcja aplikacji Streamlit dla prostego magazynu.
    Lista towarów jest przechowywana w zmiennej globalnej i jest nietrwała.
    """
    
    # 1. Konfiguracja strony
    st.set_page_config(
        page_title="Prosty Magazyn (Streamlit)",
        layout="centered"
    )
    
    st.title("📦 Prosty Magazyn")
    st.markdown("### Narzędzie do zarządzania nietrwałą listą towarów")
    st.warning("⚠️ **Uwaga:** Ta lista towarów **nie jest zapisywana**! Po zamknięciu/odświeżeniu aplikacji zostanie zresetowana.")
    
    # 2. Inicjalizacja listy towarów (jeśli nie istnieje)
    # Lista jest przechowywana w zmiennej sesji Streamlit, 
    # aby utrzymać stan podczas interakcji użytkownika (np. dodawania/usuwania),
    # ale jest resetowana przy F5 lub ponownym uruchomieniu aplikacji.
    if 'lista_towarow' not in st.session_state:
        st.session_state['lista_towarow'] = [
            "Towar A - Paleta 1", 
            "Towar B - Karton 5", 
            "Towar C - Opakowanie 12"
        ]

    # 3. Sekcja Dodawania Towaru
    st.header("➕ Dodaj Nowy Towar")
    
    with st.form(key='dodaj_towar_form'):
        nazwa_towaru = st.text_input("Nazwa Towaru i Lokalizacja (np. 'Produkt X - Regał A')", value="")
        przycisk_dodaj = st.form_submit_button("Dodaj do Magazynu")
        
        if przycisk_dodaj and nazwa_towaru:
            st.session_state['lista_towarow'].append(nazwa_towaru)
            st.success(f"Dodano: **{nazwa_towaru}**")
        elif przycisk_dodaj and not nazwa_towaru:
            st.error("Wprowadź nazwę towaru, aby dodać go do listy.")

    st.markdown("---")

    # 4. Sekcja Stan Magazynu i Usuwanie Towaru
    st.header(f"📉 Stan Magazynu: {len(st.session_state['lista_towarow'])} Pozycji")

    if not st.session_state['lista_towarow']:
        st.info("Magazyn jest pusty.")
    else:
        # Wyświetlanie listy w formie tabeli/listy z przyciskami usuwania
        towary_do_usuniecia = []
        for i, towar in enumerate(st.session_state['lista_towarow']):
            # Użycie st.columns pozwala na umieszczenie tekstu i przycisku obok siebie
            col1, col2 = st.columns([4, 1])
            col1.text(f"{i+1}. {towar}")
            
            # Unikatowy klucz dla każdego przycisku
            if col2.button("Usuń", key=f'usun_btn_{i}'):
                # Dodajemy indeks towaru do listy do usunięcia
                # Robimy to poza pętlą, aby uniknąć problemów z modyfikacją listy podczas iteracji
                towary_do_usuniecia.append(i)

        # 5. Aktualizacja listy po usunięciu
        # Usuwamy elementy od końca, aby indeksy mniejszych elementów nie uległy zmianie
        # przed usunięciem większych indeksów.
        if towary_do_usuniecia:
            # Sortujemy indeksy malejąco
            towary_do_usuniecia.sort(reverse=True)
            
            for index_do_usuniecia in towary_do_usuniecia:
                usuniety_towar = st.session_state['lista_towarow'].pop(index_do_usuniecia)
                st.success(f"Usunięto: **{usuniety_towar}**")
            
            # Wymuszenie ponownego uruchomienia skryptu, aby odświeżyć listę bez usuniętych elementów
            # (Jest to standardowa technika w Streamlit, gdy modyfikujemy dane w pętli/wyświetlaniu)
            st.rerun()


if __name__ == "__main__":
    main()
