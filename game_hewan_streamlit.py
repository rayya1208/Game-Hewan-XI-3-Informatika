import streamlit as st
import random

st.set_page_config(page_title="🐾 Tebak Hewan Zoo 🐾", layout="centered")

st.title("🐾 Tebak Hewan Zoo 🐾")
st.write("Pilih nama hewan yang benar berdasarkan gambar di bawah ini!")

# Data hewan dan gambar (gunakan URL gambar online biar bisa tampil di web)
animals = [
    ("Gajah", "https://upload.wikimedia.org/wikipedia/commons/3/37/African_Bush_Elephant.jpg"),
    ("Harimau", "https://upload.wikimedia.org/wikipedia/commons/5/56/Tiger.50.jpg"),
    ("Serigala", "https://upload.wikimedia.org/wikipedia/commons/thumb/6/68/Eurasian_wolf_2.jpg/250px-Eurasian_wolf_2.jpg"),
    ("Jerapah", "https://upload.wikimedia.org/wikipedia/commons/9/9f/Giraffe_standing.jpg"),
    ("Singa", "https://upload.wikimedia.org/wikipedia/commons/7/73/Lion_waiting_in_Namibia.jpg"),
]

# Inisialisasi session state untuk skor dan hewan
if "score" not in st.session_state:
    st.session_state.score = 0
if "correct" not in st.session_state:
    st.session_state.correct = random.choice(animals)

# Tampilkan gambar
st.image(st.session_state.correct[1], width=400)

# Pilihan jawaban
options = [st.session_state.correct[0]]
while len(options) < 4:
    animal = random.choice(animals)[0]
    if animal not in options:
        options.append(animal)
random.shuffle(options)

# Tombol pilihan
for option in options:
    if st.button(option):
        if option == st.session_state.correct[0]:
            st.success("✅ Benar! Skor kamu bertambah 20.")
            st.session_state.score += 20
        else:
            st.error(f"❌ Salah! Jawaban yang benar adalah {st.session_state.correct[0]}.")
        st.session_state.correct = random.choice(animals)
        st.rerun()

# Skor tampil di bawah
st.markdown(f"### 🧮 Skor Kamu: {st.session_state.score}")
