import streamlit as st

st.set_page_config(page_title="Personality Decoder 🔥", page_icon="🧠")

st.title("🧠 Personality Decoder ")
st.write("Answer honestly... or don’t 😏 We’ll expose you anyway.")

# Questions
q1 = st.radio("Free day plan?", 
              ["Sleep", "Learn", "Party", "Binge watch"])

q2 = st.radio("Pick a color:", 
              ["Black", "Blue", "Red", "Yellow"])

q3 = st.radio("Stress reaction?", 
              ["Ignore", "Fix it", "Talk", "Escape"])

q4 = st.radio("Your vibe?", 
              ["Creative", "Disciplined", "Confident", "Friendly"])

q5 = st.radio("Pick an animal:", 
              ["Cat", "Owl", "Lion", "Dog"])

roast_mode = st.checkbox("😈 Roast Me Mode (Be careful...)")

if st.button("Decode Me 🔍"):

    score = 0
    traits = {"Introvert":0, "Leader":0, "Logical":0, "Social":0}

    mapping = {
        "Sleep":"Introvert", "Black":"Introvert", "Ignore":"Introvert", "Creative":"Introvert", "Cat":"Introvert",
        "Learn":"Logical", "Blue":"Logical", "Fix it":"Logical", "Disciplined":"Logical", "Owl":"Logical",
        "Party":"Leader", "Red":"Leader", "Talk":"Leader", "Confident":"Leader", "Lion":"Leader",
        "Binge watch":"Social", "Yellow":"Social", "Escape":"Social", "Friendly":"Social", "Dog":"Social"
    }

    answers = [q1, q2, q3, q4, q5]

    for ans in answers:
        trait = mapping[ans]
        traits[trait] += 1
        score += 1

    # Find dominant personality
    personality = max(traits, key=traits.get)

    st.subheader("🧾 Your Personality Type:")

    if personality == "Introvert":
        result = "🖤 Mysterious Thinker"
        desc = "You observe everything, trust few, and think deeply."
        secret = "People think you're quiet... but dangerous smart."

    elif personality == "Logical":
        result = "🧠 Mastermind"
        desc = "You analyze, plan, and rarely act without thinking."
        secret = "People rely on you more than they admit."

    elif personality == "Leader":
        result = "🔥 Dominant Leader"
        desc = "Bold, confident, and naturally in charge."
        secret = "People admire you... and fear you a little."

    else:
        result = "🌟 Social Magnet"
        desc = "You bring energy, fun, and connection everywhere."
        secret = "People feel happy around you."

    st.success(result)
    st.write(desc)
    st.write(f"😏 Secret: {secret}")

    # Percent breakdown
    st.subheader("📊 Personality Breakdown")
    total = sum(traits.values())
    for t in traits:
        percent = int((traits[t]/total)*100)
        st.write(f"{t}: {percent}%")

    # Roast mode
    if roast_mode:
        st.subheader("😈 Brutal Roast:")

        if personality == "Introvert":
            st.error("You don’t hate people… just 99% of them. Also, reply to messages maybe?")

        elif personality == "Logical":
            st.error("You overthink so much that even your overthinking needs planning.")

        elif personality == "Leader":
            st.error("You love being in charge… even when nobody asked 💀")

        else:
            st.error("You call it 'being social'… but you just can’t sit alone for 5 minutes 😭")

    # Share feature
    st.subheader("📤 Share Your Result")
    share_text = f"I got '{result}' on Personality Decoder 🔥 Try it yourself!"
    st.code(share_text)

    st.balloons()