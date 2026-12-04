import random
import uuid

import streamlit as st

from qcm_data import QCM_DATA


REQUEUE_ON_CORRECT = 1
MIN_REQUEUE_ON_WRONG = 3
MAX_REQUEUE_ON_WRONG = 4


def init_chapter_session(subject: str, chapter: str) -> None:
    """Initialise ou réinitialise la file de questions du chapitre."""
    questions = [
        {"id": question_id, "question": question.copy(), "confirmation": False}
        for question_id, question in enumerate(QCM_DATA[subject][chapter])
    ]
    random.shuffle(questions)

    st.session_state.current_subject = subject
    st.session_state.current_chapter = chapter
    st.session_state.queue = questions
    st.session_state.total_questions = len(questions)
    st.session_state.validated_count = 0
    st.session_state.wrong_count = 0
    st.session_state.step = 0
    st.session_state.feedback = None
    st.session_state.session_id = uuid.uuid4().hex


def main() -> None:
    st.set_page_config(
        page_title="Entraînement QCM",
        page_icon="🎓",
        layout="centered",
    )

    if not QCM_DATA:
        st.error("Aucune matière n’est disponible. Ajoute des QCM dans qcm_data.py.")
        return

    st.sidebar.title("📚 Navigation")
    subjects = list(QCM_DATA)
    selected_subject = st.sidebar.selectbox("Choisis une matière :", subjects)

    chapters = list(QCM_DATA[selected_subject])
    if not chapters:
        st.info(
            f"Aucun chapitre n’est encore renseigné pour « {selected_subject} ». "
            "Ajoute tes chapitres dans qcm_data.py."
        )
        return

    selected_chapter = st.sidebar.selectbox("Choisis un chapitre :", chapters)

    if (
        "current_subject" not in st.session_state
        or st.session_state.current_subject != selected_subject
        or st.session_state.current_chapter != selected_chapter
    ):
        init_chapter_session(selected_subject, selected_chapter)

    if st.sidebar.button("🔄 Recommencer ce chapitre"):
        init_chapter_session(selected_subject, selected_chapter)
        st.rerun()

    st.title(f"🎓 {selected_subject}")
    st.subheader(selected_chapter)

    remaining = len(st.session_state.queue)
    validated = st.session_state.validated_count
    total_questions = st.session_state.total_questions
    progress = validated / total_questions if total_questions else 0.0

    st.progress(progress)
    if total_questions:
        st.caption(
            f"Progression : **{int(progress * 100)} %** — "
            f"Questions validées : **{validated}/{total_questions}** | "
            f"Passages restants dans la file : **{remaining}**"
        )
    st.divider()

    if total_questions == 0:
        st.info(
            "Aucune question n’est encore renseignée dans ce chapitre. "
            "Ajoute tes QCM dans qcm_data.py."
        )
        return

    if remaining == 0:
        st.balloons()
        st.success("🎉 Bravo ! Tu as validé toutes les questions de ce chapitre.")
        col1, col2 = st.columns(2)
        col1.metric("Bonnes réponses", validated)
        col2.metric("Erreurs commises", st.session_state.wrong_count)

        if st.button("Rejouer le chapitre", type="primary"):
            init_chapter_session(selected_subject, selected_chapter)
            st.rerun()
        return

    current_item = st.session_state.queue[0]
    current_question = current_item["question"]
    stored_answers = current_question["answer"]
    correct_answers = (
        [stored_answers] if isinstance(stored_answers, str) else stored_answers
    )
    correct_answer_text = " ; ".join(correct_answers)
    st.markdown(f"### {current_question['question']}")

    st.markdown("Sélectionne ta ou tes réponses :")
    user_choice = [
        option
        for option_index, option in enumerate(current_question["options"])
        if st.checkbox(
            option,
            key=(
                f"answer_{st.session_state.session_id}_"
                f"{st.session_state.step}_{option_index}"
            ),
            disabled=st.session_state.feedback is not None,
        )
    ]

    if st.session_state.feedback is None:
        if st.button(
            "Valider la réponse",
            type="primary",
            disabled=not user_choice,
        ):
            is_correct = set(user_choice) == set(correct_answers)
            remaining_queue = st.session_state.queue[1:]
            question_id = current_item["id"]
            pending_confirmation = next(
                (
                    item
                    for item in remaining_queue
                    if item["id"] == question_id and item["confirmation"]
                ),
                None,
            )
            remaining_queue = [
                item for item in remaining_queue if item["id"] != question_id
            ]

            if is_correct:
                if current_item["confirmation"]:
                    st.session_state.validated_count += 1
                    requeued = 0
                elif pending_confirmation is not None:
                    remaining_queue.append(pending_confirmation)
                    requeued = 0
                else:
                    requeued = REQUEUE_ON_CORRECT
            else:
                st.session_state.wrong_count += 1
                requeued = random.randint(
                    MIN_REQUEUE_ON_WRONG,
                    MAX_REQUEUE_ON_WRONG,
                )

            for _ in range(requeued):
                insert_position = random.randint(0, len(remaining_queue))
                remaining_queue.insert(
                    insert_position,
                    {
                        "id": question_id,
                        "question": current_question.copy(),
                        "confirmation": is_correct,
                    },
                )

            st.session_state.queue = [current_item] + remaining_queue
            st.session_state.feedback = {
                "is_correct": is_correct,
                "requeued": requeued,
            }
            st.rerun()
    else:
        feedback = st.session_state.feedback
        if feedback["is_correct"]:
            message = "✅ Bonne réponse !"
            if feedback["requeued"] > 0:
                message += (
                    f" Elle reviendra {feedback['requeued']} fois pour confirmation."
                )
            st.success(message)
        else:
            st.error(
                f"❌ Mauvaise réponse. La bonne réponse était : "
                f"**{correct_answer_text}**.\n\n"
                f"Cette question a été replacée **{feedback['requeued']} fois** "
                "aléatoirement dans la file."
            )

        explanation = current_question.get("explanation")
        if explanation:
            st.info(f"💡 **Explication :** {explanation}")

        if st.button("Question suivante ➡️", type="primary"):
            st.session_state.queue.pop(0)
            st.session_state.feedback = None
            st.session_state.step += 1
            st.rerun()


if __name__ == "__main__":
    main()
