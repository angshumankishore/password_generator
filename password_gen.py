
import random 
import streamlit as st
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','(',')','%','&']

st.title("Welcome to Password Generator ")
st.write("Choose how strong you want your password to be:")

nr_letters = st.number_input(
    "Number of Letters \n",
    min_value = 0,
    max_value = 50,
    value = 5
)
nr_numbers = st.number_input(
    "Number of Numbers\n",
    min_value = 0,
    max_value = 50,
    value = 5
)
nr_symbols = st.number_input(
    "Number of Symbols\n",
    min_value = 0,
    max_value = 50,
    value = 6
)

if st.button("Generate Password"): 
    answer = []

    for i in range(int(nr_letters)): 
        answer.append(random.choice(letters))

    for j in range(int(nr_numbers)): 
        answer.append(random.choice(numbers))

    for _ in range(int(nr_symbols)): 
        answer.append(random.choice(symbols))

    random.shuffle(answer)

    password = "".join(answer)
    st.success("Your password is:")
    st.code(password, language="text")
