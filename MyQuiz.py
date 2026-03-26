import streamlit as st
import pandas as pd
import os

QUESTION_FILE = "Questions.txt"
ANSWER_FILE = "Answers.txt"

#Clears file everytime code runs
if "file_cleared" not in st.session_state:
    try:
        f = open(ANSWER_FILE, "w", encoding="utf-8")
        f.write("Name\tQ1\tQ2\tQ3\tQ4\tScore\tPercentage\n")
        f.close()
    except:
        st.error("Could not clear the answer file.")
    st.session_state.file_cleared = True

#Read questions from question bank
def load_questions():
    questions = []
    if os.path.exists(QUESTION_FILE):
        try:
            f = open(QUESTION_FILE, "r", encoding="utf-8")
            lines = f.readlines()
            f.close()
            for line in lines:
                line = line.strip()
                if line != "":
                    parts = line.split(":")
                    if len(parts) >= 7:
                        q = {}
                        q['id'] = parts[0]
                        q['correct_ans_letter'] = parts[1].strip().upper()
                        q['question_text'] = parts[2]
                        q['choices'] = [parts[3], parts[4], parts[5], parts[6]]
                        if len(parts) >= 8 and parts[7].strip() != "":
                            q['image'] = parts[7].strip()
                        else:
                            q['image'] = "None"
                        questions.append(q)
        except:
            st.error("Error reading question file.")
    return questions

#save answers into answers.txt
def save_answers(name, answers, score):
    total_q = 4
    percentage = (score / total_q) * 100
    while len(answers) < 4:
        answers.append("-")
    answers = answers[:4]
    row = name + "\t" + answers[0] + "\t" + answers[1] + "\t" + answers[2] + "\t" + answers[3] + "\t" + str(score) + "\t" + str(round(percentage, 2)) + "%\n"
    try:
        f = open(ANSWER_FILE, "a", encoding="utf-8")
        f.write(row)
        f.close()
    except:
        st.error("Could not save answers.")

def get_total_participants():
    if os.path.exists(ANSWER_FILE):
        try:
            df = pd.read_csv(ANSWER_FILE, sep="\t")
            return len(df)
        except:
            return 0
    return 0

if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'questions' not in st.session_state:
    st.session_state.questions = load_questions()
if 'q_idx' not in st.session_state:
    st.session_state.q_idx = 0
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = {}
if 'participant_name' not in st.session_state:
    st.session_state.participant_name = ""
if 'last_score' not in st.session_state:
    st.session_state.last_score = 0
if 'detailed_results' not in st.session_state:
    st.session_state.detailed_results = []

def go_next():
    if st.session_state.q_idx < len(st.session_state.questions) - 1:
        st.session_state.q_idx += 1

def go_prev():
    if st.session_state.q_idx > 0:
        st.session_state.q_idx -= 1

def submit_quiz():
    score = 0
    user_answers_letters = []
    ans_map = {0: "A", 1: "B", 2: "C", 3: "D"}
    detailed_data = []

    for i in range(len(st.session_state.questions)):
        q = st.session_state.questions[i]
        user_choice = st.session_state.user_answers.get(i, None)

        if user_choice in q['choices']:
            index = q['choices'].index(user_choice)
            letter = ans_map[index]
        else:
            letter = "-"
        user_answers_letters.append(letter)

        if letter == q['correct_ans_letter']:
            score += 1

        detailed_data.append({
            "Question": "Q" + str(i+1),
            "Your Answer": letter,
            "Correct Answer": q['correct_ans_letter']
        })

    save_answers(st.session_state.participant_name, user_answers_letters, score)
    st.session_state.last_score = score
    st.session_state.detailed_results = detailed_data
    st.session_state.page = 'result'

#Showing the home screen
if st.session_state.page == 'home':
    st.title("Malaysian Food and Beverage quiz!")
    name_input = st.text_input("Please enter your name:")

    if st.button("Start Quiz"):
        if len(st.session_state.questions) == 0:
            st.error("No questions found!")
        elif name_input.strip() != "":
            st.session_state.participant_name = name_input.strip()
            st.session_state.q_idx = 0
            st.session_state.user_answers = {}
            st.session_state.page = 'quiz'
            st.rerun()
        else:
            st.error("Please enter your name")

    total_users = get_total_participants()
    st.info("Total Participants: " + str(total_users) + " / 5.")

    #Show summary button if 5 participants
    if total_users >= 5:
        if st.button("Show Summary Table"):
            st.session_state.page = 'summary'
            st.rerun()


#Summary Page
elif st.session_state.page == 'summary':
    st.title("Quiz Summary Table")

    if os.path.exists(ANSWER_FILE):
        try:
            df_summary = pd.read_csv(ANSWER_FILE, sep="\t")
            st.dataframe(df_summary[['Name', 'Score']], use_container_width=True)
        except:
            st.error("Could not load summary table.")
    else:
        st.warning("No answers submitted yet.")

    if st.button("Quit"):
        st.session_state.page = 'home'
        st.session_state.participant_name = ""
        st.session_state.detailed_results = []
        st.rerun()
    st.title("Malaysian Food and Beverage quiz!")
    name_input = st.text_input("Please enter your name:")

    if st.button("Start Quiz"):
        if len(st.session_state.questions) == 0:
            st.error("No questions found!")
        elif name_input.strip() != "":
            st.session_state.participant_name = name_input.strip()
            st.session_state.q_idx = 0
            st.session_state.user_answers = {}
            st.session_state.page = 'quiz'
            st.rerun()
        else:
            st.error("Please enter your name")

    total_users = get_total_participants()
    st.info("Total Participants: " + str(total_users) + " / 5.")

#Showing quiz accordingly
elif st.session_state.page == 'quiz':
    st.subheader("Student Name: " + st.session_state.participant_name)
    q_index = st.session_state.q_idx
    q = st.session_state.questions[q_index]

    st.write("### Question " + str(q_index + 1))
    st.write("**" + q['question_text'] + "**")

    image_file = q['image']
    if image_file.lower() != "none":
        if os.path.exists(image_file):
            st.image(image_file, width=400)
        else:
            st.warning("Image file not found!")

    current_val = st.session_state.user_answers.get(q_index, None)
    if current_val in q['choices']:
        choice_idx = q['choices'].index(current_val)
    else:
        choice_idx = 0

    selected_option = st.radio(
        "Select your answer:",
        q['choices'],
        index=choice_idx,
        key="radio_" + str(q_index)
    )
    st.session_state.user_answers[q_index] = selected_option

    st.write("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        if q_index > 0:
            st.button("Previous", on_click=go_prev)
    with col2:
        if q_index < len(st.session_state.questions) - 1:
            st.button("Next", on_click=go_next)
    with col3:
        if q_index == len(st.session_state.questions) - 1:
            st.button("Submit Quiz", on_click=submit_quiz, type="primary")

#Shows result after a participant has submitted the quiz
elif st.session_state.page == 'result':
    st.title("Quiz Completed!")
    st.success("Your answers have been saved.")

    st.write("### Let’s see your results!")
    st.write("Name: " + st.session_state.participant_name)
    st.write("Score: " + str(st.session_state.last_score) + " / " + str(len(st.session_state.questions)))

    df_details = pd.DataFrame(st.session_state.detailed_results)

    def highlight_rows(row):
        if row['Your Answer'] == row['Correct Answer']:
            return ['background-color: #d4edda; color: #155724'] * len(row)
        else:
            return ['background-color: #f8d7da; color: #721c24'] * len(row)  

    st.dataframe(df_details.style.apply(highlight_rows, axis=1), use_container_width=True, hide_index=True)

    st.write("---")
    if st.button("Quit"):
        st.session_state.page = 'home'
        st.session_state.participant_name = ""
        st.session_state.detailed_results = []
        st.rerun()