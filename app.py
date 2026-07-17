import streamlit as st

# --- Helper Functions ---
def alphabet_to_num(char):
    if 'a' <= char <= 'z':
        return ord(char) - ord('a') + 1
    elif 'A' <= char <= 'Z':
        return ord(char) - ord('A') + 1
    return None

def num_to_alphabet(num, is_upper):
    num = (num - 1) % 26 + 1
    if is_upper:
        return chr(num + ord('A') - 1)
    return chr(num + ord('a') - 1)

def transform_word(word):
    if not word:
        return ""
    
    chars = list(word)
    ref_idx = -1
    for i, c in enumerate(chars):
        if c.isalnum():
            ref_idx = i
            break
            
    if ref_idx == -1:
         return word
         
    ref_char = chars[ref_idx]
    result = list(chars)
    
    if ref_char.isalpha():
        R = alphabet_to_num(ref_char)
        for i in range(ref_idx + 1, len(chars)):
            c = chars[i]
            if c.isalpha():
                L = alphabet_to_num(c)
                new_val = 2 * R - L
                result[i] = num_to_alphabet(new_val, c.isupper())
                
    elif ref_char.isdigit():
        R = int(ref_char)
        for i in range(ref_idx + 1, len(chars)):
            c = chars[i]
            if c.isdigit():
                L = int(c)
                new_val = 2 * R - L
                result[i] = str(new_val % 10)
                
    return "".join(result)

def cipher_decipher(text):
    words = text.split(" ")
    processed_words = [transform_word(w) for w in words]
    return " ".join(processed_words)

# --- Streamlit UI Design ---
st.set_page_config(page_title="Reflection Cipher", page_icon="🔐", layout="centered")

st.title("🔐 Reflection Cipher")
st.write("Enter your text below. Because this cipher is completely symmetrical, typing encoded text here will instantly decode it!")

# Text input
user_input = st.text_area("Your Text:", height=150, placeholder="Type your secret message here...")

if user_input:
    # Process text
    output = cipher_decipher(user_input)
    
    st.subheader("Result:")
    st.info(output)
    
    # Quick copy helper
    st.code(output, language="")
