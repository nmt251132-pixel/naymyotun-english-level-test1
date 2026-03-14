import streamlit as st
import time

# စာမျက်နှာ Setup
st.set_page_config(page_title="Professional English Assessment", page_icon="🎓", layout="centered")

# Custom CSS နဲ့ ဒီဇိုင်းပြင်ဆင်ခြင်း
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #007bff; color: white; }
    .result-card { padding: 30px; border-radius: 15px; background-color: white; border-left: 10px solid #007bff; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# ခေါင်းစဉ်ပိုင်း
st.markdown("<h1 style='text-align: center; color: #1E3A8A;'>🎓 Youth Training Centre🎓</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280;'>English Level Assessment</p>", unsafe_allow_html=True)
st.divider()

 
 
quiz_data = {
    "Part 1: Basic Grammar (Tenses & Pronouns)": [
        {"q": "1. He ___ a student last year.", "o": ["is", "am", "was", "were"], "a": "was"},
        {"q": "2. We ___ football every Sunday.", "o": ["play", "plays", "playing", "played"], "a": "play"},
        {"q": "3. Look! The bird ___ in the sky.", "o": ["fly", "flies", "is flying", "flew"], "a": "is flying"},
        {"q": "4. My mother ___ delicious food for us yesterday.", "o": ["cook", "cooks", "cooked", "cooking"], "a": "cooked"},
        {"q": "5. I ___ my homework yet.", "o": ["don't finish", "haven't finished", "didn't finish", "not finish"], "a": "haven't finished"},
        {"q": "6. ___ you ever been to Yangon?", "o": ["Do", "Did", "Have", "Has"], "a": "Have"},
        {"q": "7. She ___ English for five years now.", "o": ["study", "studies", "is studying", "has been studying"], "a": "has been studying"},
        {"q": "8. They ___ to the cinema tomorrow.", "o": ["go", "goes", "will go", "went"], "a": "will go"},
        {"q": "9. This pen belongs to me. It is ___.", "o": ["my", "me", "mine", "myself"], "a": "mine"},
        {"q": "10. ___ is calling you on the phone.", "o": ["Someone", "Anyone", "No one", "Anything"], "a": "Someone"}
    ],
    "Part 2: Vocabulary & Daily Usage": [
        {"q": "11. A person who flies an airplane is a ___.", "o": ["driver", "pilot", "sailor", "engineer"], "a": "pilot"},
        {"q": "12. The opposite of 'difficult' is ___.", "o": ["hard", "easy", "soft", "strong"], "a": "easy"},
        {"q": "13. I am ___ because I didn't eat breakfast.", "o": ["thirsty", "hungry", "angry", "sleepy"], "a": "hungry"},
        {"q": "14. We use a ___ to cut paper.", "o": ["knife", "scissors", "hammer", "saw"], "a": "scissors"},
        {"q": "15. 'To start again' means to ___.", "o": ["resume", "stop", "finish", "end"], "a": "resume"},
        {"q": "16. Which one is a fruit?", "o": ["Potato", "Carrot", "Apple", "Cabbage"], "a": "Apple"},
        {"q": "17. My father's brother is my ___.", "o": ["aunt", "cousin", "uncle", "nephew"], "a": "uncle"},
        {"q": "18. A place where books are kept is a ___.", "o": ["kitchen", "library", "stadium", "gym"], "a": "library"},
        {"q": "19. Be careful! The knife is very ___.", "o": ["blunt", "sharp", "long", "heavy"], "a": "sharp"},
        {"q": "20. I usually ___ up at 6 AM.", "o": ["get", "stand", "go", "take"], "a": "get"}
    ],
    "Part 3: Prepositions & Conjunctions": [
        {"q": "21. The cat is sitting ___ the table.", "o": ["in", "on", "at", "between"], "a": "on"},
        {"q": "22. I go to school ___ bus.", "o": ["by", "with", "on", "in"], "a": "by"},
        {"q": "23. My birthday is ___ June.", "o": ["on", "at", "in", "to"], "a": "in"},
        {"q": "24. I like coffee, ___ I don't like tea.", "o": ["and", "but", "so", "because"], "a": "but"},
        {"q": "25. He stayed at home ___ it was raining.", "o": ["but", "so", "because", "although"], "a": "because"},
        {"q": "26. She is interested ___ learning music.", "o": ["on", "at", "in", "with"], "a": "in"},
        {"q": "27. Wait for me ___ the bus stop.", "o": ["in", "on", "at", "under"], "a": "at"},
        {"q": "28. I have been here ___ 9 o'clock.", "o": ["for", "since", "until", "by"], "a": "since"},
        {"q": "29. Divide the cake ___ the three children.", "o": ["between", "among", "with", "to"], "a": "among"},
        {"q": "30. He is good ___ playing guitar.", "o": ["in", "at", "on", "with"], "a": "at"}
    ],
    "Part 4: Intermediate Structure": [
        {"q": "31. If I were you, I ___ that car.", "o": ["buy", "will buy", "would buy", "bought"], "a": "would buy"},
        {"q": "32. The window ___ by the boy yesterday.", "o": ["break", "broke", "was broken", "is broken"], "a": "was broken"},
        {"q": "33. She is the girl ___ won the prize.", "o": ["who", "which", "whose", "whom"], "a": "who"},
        {"q": "34. This is the house ___ I was born.", "o": ["which", "where", "who", "that"], "a": "where"},
        {"q": "35. You ___ smoke here. It's forbidden.", "o": ["don't have to", "mustn't", "needn't", "won't"], "a": "mustn't"},
        {"q": "36. I am looking forward to ___ you.", "o": ["see", "saw", "seeing", "seen"], "a": "seeing"},
        {"q": "37. He is ___ than his brother.", "o": ["tall", "taller", "tallest", "as tall"], "a": "taller"},
        {"q": "38. ___ you finish your work, you can go home.", "o": ["As soon as", "While", "During", "Since"], "a": "As soon as"},
        {"q": "39. I don't know ___ he lives.", "o": ["what", "where", "who", "which"], "a": "where"},
        {"q": "40. This cake was made ___ my sister.", "o": ["by", "with", "from", "at"], "a": "by"}
    ],
    "Part 5: Common Phrases & Expressions": [
        {"q": "41. 'Give me a hand' means ___.", "o": ["Give me your hand", "Help me", "Shake hands", "Clap"], "a": "Help me"},
        {"q": "42. How often do you exercise?", "o": ["Once a week", "Yes, I do", "At the gym", "In the morning"], "a": "Once a week"},
        {"q": "43. What's the matter?", "o": ["It's 5 o'clock", "I have a headache", "My name is Zin Zin", "I am a teacher"], "a": "I have a headache"},
        {"q": "44. 'Never mind' means ___.", "o": ["Don't worry about it", "Don't forget", "I don't like it", "Think again"], "a": "Don't worry about it"},
        {"q": "45. Would you like some coffee?", "o": ["Yes, please", "No, I am not", "I like tea", "It's cold"], "a": "Yes, please"},
        {"q": "46. ___ is it from here to the airport?", "o": ["How long", "How far", "How much", "How many"], "a": "How far"},
        {"q": "47. Take care!", "o": ["You too", "Yes, I take", "I don't care", "Thank you"], "a": "You too"},
        {"q": "48. 'Piece of cake' means ___.", "o": ["A slice of bread", "Something very easy", "A birthday gift", "Food"], "a": "Something very easy"},
        {"q": "49. I'm sorry I'm late.", "o": ["It doesn't matter", "You are welcome", "Good luck", "Thank you"], "a": "It doesn't matter"},
        {"q": "50. Could you tell me the time, please?", "o": ["Yes, it is", "It's half past ten", "I have a watch", "Time is money"], "a": "It's half past ten"}
    ],
    "Part 6: Adjectives & Comparisons": [
        {"q": "51. This exercise is ___ than the previous one.", "o": ["easy", "easier", "easiest", "more easy"], "a": "easier"},
        {"q": "52. Everest is the ___ mountain in the world.", "o": ["high", "higher", "highest", "most high"], "a": "highest"},
        {"q": "53. My car is not as ___ as yours.", "o": ["fast", "faster", "fastest", "more fast"], "a": "fast"},
        {"q": "54. She is a very ___ person. Everyone likes her.", "o": ["kind", "kindly", "kinder", "kindest"], "a": "kind"},
        {"q": "55. Are you ___ in history?", "o": ["interest", "interesting", "interested", "interests"], "a": "interested"},
        {"q": "56. The movie was so ___ that I fell asleep.", "o": ["bore", "boring", "bored", "bores"], "a": "boring"},
        {"q": "57. He speaks English ___.", "o": ["good", "well", "better", "best"], "a": "well"},
        {"q": "58. It was the ___ day of my life.", "o": ["bad", "worse", "worst", "badly"], "a": "worst"},
        {"q": "59. Gold is ___ expensive than silver.", "o": ["much", "more", "most", "very"], "a": "more"},
        {"q": "60. I'm ___ today than I was yesterday.", "o": ["happy", "happier", "happiest", "more happy"], "a": "happier"}
    ],
    "Part 7: Modal Verbs & Advice": [
        {"q": "61. You ___ see a doctor. You look very ill.", "o": ["can", "should", "might", "may"], "a": "should"},
        {"q": "62. ___ I use your phone, please?", "o": ["Must", "Should", "May", "Will"], "a": "May"},
        {"q": "63. It ___ rain later, so take an umbrella.", "o": ["must", "can", "might", "should"], "a": "might"},
        {"q": "64. You ___ park here. It's a 'No Parking' zone.", "o": ["mustn't", "don't have to", "needn't", "can"], "a": "mustn't"},
        {"q": "65. I ___ swim when I was five years old.", "o": ["can", "could", "should", "may"], "a": "could"},
        {"q": "66. You ___ finish your homework before you go out.", "o": ["has to", "must", "might", "may"], "a": "must"},
        {"q": "67. We ___ hurry or we will miss the train.", "o": ["can", "should", "may", "might"], "a": "should"},
        {"q": "68. ___ you like some more tea?", "o": ["Will", "Shall", "Would", "Can"], "a": "Would"},
        {"q": "69. He ___ be at home. His car is in the driveway.", "o": ["must", "can't", "shouldn't", "might not"], "a": "must"},
        {"q": "70. You ___ pay now. You can pay later.", "o": ["mustn't", "don't have to", "can't", "shouldn't"], "a": "don't have to"}
    ],
    "Part 8: Advanced Vocabulary (Synonyms & Antonyms)": [
        {"q": "71. What is the synonym of 'Enormous'?", "o": ["Small", "Huge", "Tiny", "Weak"], "a": "Huge"},
        {"q": "72. What is the antonym of 'Victory'?", "o": ["Success", "Win", "Defeat", "Pride"], "a": "Defeat"},
        {"q": "73. A person who is very 'brave' is ___.", "o": ["scared", "courageous", "weak", "quiet"], "a": "courageous"},
        {"q": "74. 'To purchase' means to ___.", "o": ["sell", "give", "buy", "take"], "a": "buy"},
        {"q": "75. If a room is 'vacant', it is ___.", "o": ["full", "empty", "dirty", "clean"], "a": "empty"},
        {"q": "76. What is the opposite of 'Ancient'?", "o": ["Old", "Modern", "Historic", "Traditional"], "a": "Modern"},
        {"q": "77. 'Annual' means happening once every ___.", "o": ["month", "week", "day", "year"], "a": "year"},
        {"q": "78. 'To vanish' means to ___.", "o": ["appear", "disappear", "arrive", "stay"], "a": "disappear"},
        {"q": "79. A 'brief' meeting is a ___ meeting.", "o": ["long", "short", "boring", "important"], "a": "short"},
        {"q": "80. 'Wealthy' is another word for ___.", "o": ["poor", "healthy", "rich", "famous"], "a": "rich"}
    ],
    "Part 9: Passive Voice & Indirect Speech": [
        {"q": "81. The letter ___ yesterday.", "o": ["was sent", "is sent", "sent", "will be sent"], "a": "was sent"},
        {"q": "82. Rice ___ in many Asian countries.", "o": ["grow", "is grown", "grown", "are grown"], "a": "is grown"},
        {"q": "83. This bridge ___ in 1990.", "o": ["built", "was built", "is built", "was building"], "a": "was built"},
        {"q": "84. He told me that he ___ tired.", "o": ["is", "was", "has been", "be"], "a": "was"},
        {"q": "85. She asked me where I ___.", "o": ["live", "lived", "living", "lives"], "a": "lived"},
        {"q": "86. Romeo and Juliet ___ by Shakespeare.", "o": ["wrote", "was written", "is written", "were written"], "a": "was written"},
        {"q": "87. The criminal ___ by the police last night.", "o": ["is caught", "was caught", "caught", "has caught"], "a": "was caught"},
        {"q": "88. He said, 'I am happy.' (Indirect: He said that he ___ happy.)", "o": ["is", "was", "will be", "be"], "a": "was"},
        {"q": "89. My phone ___ stolen while I was sleeping.", "o": ["is", "was", "were", "be"], "a": "was"},
        {"q": "90. Thousands of people ___ to the concert next week.", "o": ["come", "will come", "are coming", "came"], "a": "will come"}
    ],
    "Part 10: Idioms & Advanced Phrases": [
        {"q": "91. 'Under the weather' means ___.", "o": ["Raining", "Feeling sick", "Happy", "Hot"], "a": "Feeling sick"},
        {"q": "92. 'Call it a day' means ___.", "o": ["Start working", "Stop working", "Wake up", "Go out"], "a": "Stop working"},
        {"q": "93. 'Once in a blue moon' means ___.", "o": ["Very often", "Very rarely", "Every night", "Never"], "a": "Very rarely"},
        {"q": "94. 'Hit the books' means ___.", "o": ["To study hard", "To throw books", "To buy books", "To read a story"], "a": "To study hard"},
        {"q": "95. 'Keep an eye on' means ___.", "o": ["To look away", "To watch carefully", "To close your eyes", "To blink"], "a": "To watch carefully"},
        {"q": "96. 'Better late than never' means ___.", "o": ["Being late is good", "Arriving late is better than not at all", "Never arrive late", "Don't come"], "a": "Arriving late is better than not at all"},
        {"q": "97. 'Break the ice' means ___.", "o": ["Make someone angry", "Make people feel relaxed", "Freeze something", "Eat ice"], "a": "Make people feel relaxed"},
        {"q": "98. 'Let the cat out of the bag' means ___.", "o": ["To lose a pet", "To tell a secret", "To buy a cat", "To be mean"], "a": "To tell a secret"},
        {"q": "99. 'Cost an arm and a leg' means ___.", "o": ["Very cheap", "Very expensive", "A gift", "Free"], "a": "Very expensive"},
        {"q": "100. 'Piece of cake' means ___.", "o": ["Very hard", "Very easy", "Delicious", "A snack"], "a": "Very easy"}
    ]
}

# ဖြေဆိုသူ၏ အချက်အလက်ယူခြင်း
with st.sidebar:
    st.header("Candidate Information")
    name = st.text_input("Full Name", placeholder="Zin Zin")
    email = st.text_input("Email Address")
    st.info("မေးခွန်းအားလုံးကို ဖြေဆိုပြီးပါက Submit ကို နှိပ်ပါ")

# Quiz Form စတင်ခြင်း
score = 0
total_q = sum(len(v) for v in quiz_data.values())

with st.form("professional_quiz"):
    for category, questions in quiz_data.items():
        st.markdown(f"### 📍 {category}")
        for i, item in enumerate(questions):
            user_ans = st.radio(item["q"], item["o"], key=f"{category}_{i}", horizontal=True)
            if user_ans == item["a"]:
                score += 1
        st.divider()
    
    submitted = st.form_submit_button("Submit Assessment")

# ရလဒ်ထုတ်ပြန်ခြင်း
if submitted:
    if not name:
        st.error("ကျေးဇူးပြု၍ အမည် အရင်ဖြည့်ပေးပါခင်ဗျာ။")
    else:
        with st.spinner('ရလဒ်ကို တွက်ချက်နေပါသည်...'):
            time.sleep(1.5)
        
        st.balloons()
        percentage = (score / total_q) * 100
        
        # Level သတ်မှတ်ခြင်း
        if percentage >= 80:
            level, desc = "Advanced (C1/C2)", "သင်သည် အင်္ဂလိပ်စာကို ကျွမ်းကျင်စွာ အသုံးချနိုင်သူဖြစ်သည်။"
            status_color = "#10B981"
        elif percentage >= 50:
            level, desc = "Intermediate (B1/B2)", "သင်သည် ပုံမှန်ဆက်သွယ်ပြောဆိုမှုများတွင် အဆင်ပြေစွာ အသုံးပြုနိုင်သည်။"
            status_color = "#3B82F6"
        else:
            level, desc = "Elementary (A1/A2)", "သင်သည် အခြေခံသဘောတရားများကို ထပ်မံလေ့လာရန် လိုအပ်ပါသေးသည်။"
            status_color = "#F59E0B"

        # Result Card Display
        st.markdown(f"""
            <div class="result-card" style="border-left-color: {status_color};">
                <h2 style="color: {status_color};">Hello, {name}!</h2>
                <h4>Your Result: {score} / {total_q} ({int(percentage)}%)</h4>
                <hr>
                <h3>Your Level: {level}</h3>
                <p>{desc}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.progress(percentage / 100)