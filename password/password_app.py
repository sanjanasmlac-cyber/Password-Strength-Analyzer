import streamlit as st
import re
import random
import string
import requests
import hashlib

# -----------------------------------
# Password Strength Checker
# -----------------------------------
def check_password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 30
    elif len(password) >= 8:
        score += 20
        suggestions.append("Use 12+ characters for better protection.")
    else:
        score += 5
        suggestions.append("Password is too short. Use 12+ characters.")

    if re.search(r'[A-Z]', password):
        score += 15
    else:
        suggestions.append("Add uppercase letter (A-Z).")

    if re.search(r'[a-z]', password):
        score += 15
    else:
        suggestions.append("Add lowercase letter (a-z).")

    if re.search(r'[0-9]', password):
        score += 15
    else:
        suggestions.append("Include numbers (0-9).")

    if re.search(r'[^A-Za-z0-9]', password):
        score += 15
    else:
        suggestions.append("Add special characters (@, $, %, !, & etc.).")

    if score < 40:
        level = "🔴 Weak"
    elif score < 70:
        level = "🟡 Medium"
    else:
        level = "🟢 Strong"

    return score, level, suggestions

# -----------------------------------
# Data Breach Check
# -----------------------------------
def check_breach(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    res = requests.get(url)

    if suffix in res.text:
        return True
    return False

# -----------------------------------
# Random Password Generator
# -----------------------------------
def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&*?"
    return ''.join(random.choice(chars) for _ in range(14))

# -----------------------------------
# Streamlit UI
# -----------------------------------
st.set_page_config(page_title="Password Protector 🔐", page_icon="🔐", layout="centered")

st.title("🔐 Password Protector — Check Your Password Strength")
st.write("💡 Enter a password below to test strength, check breach, and get improvement tips.")

password = st.text_input("Enter Password", type="password")

if st.button("Analyze 🔍"):
    if password:
        score, level, suggestions = check_password_strength(password)

        st.subheader(f"📊 Score: {score}/100 — {level}")

        if suggestions:
            st.write("🛠 **Suggestions to Improve:**")
            for s in suggestions:
                st.write("✔", s)

        breached = check_breach(password)
        if breached:
            st.error("🚨 Your password has been leaked in a real data breach! Change immediately.")
        else:
            st.success("✅ No breach found. Your password is NOT leaked online.")

        # Friendly AI-style message
        st.info(f"🤖 **AI Advice:** This password is {level.replace('🟢','quite strong').replace('🟡','okay but needs improvement').replace('🔴','very weak')} — { 'security risk detected!' if breached else 'keep improving for maximum safety.'}")

# Password generator
st.write("---")
st.subheader("⚡ Need a strong password?")
if st.button("Generate Strong Password"):
    new_pwd = generate_password()
    st.success(f"🔒 Suggested Password: `{new_pwd}`")