import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="CGPA Forecasting System",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Academic Performance and CGPA Forecasting System")

st.write(
    "This app helps engineering students predict future CGPA, calculate required SGPA, "
    "compare future SGPA scenarios, analyze semester-wise CGPA trends, and estimate backlog impact."
)

st.sidebar.header("Student Academic Details")

declared_sem = st.sidebar.number_input(
    "Number of declared semesters",
    min_value=1,
    max_value=8,
    value=4
)

current_cgpa = st.sidebar.number_input(
    "Current CGPA",
    min_value=0.0,
    max_value=10.0,
    value=5.03,
    step=0.01
)

completed_credits = st.sidebar.number_input(
    "Completed credits",
    min_value=1.0,
    value=60.0,
    step=1.0
)

target_sem = st.sidebar.number_input(
    "Predict CGPA up to semester",
    min_value=int(declared_sem) + 1,
    max_value=8,
    value=8
)

expected_future_sgpa = st.sidebar.number_input(
    "Expected future average SGPA",
    min_value=0.0,
    max_value=10.0,
    value=8.0,
    step=0.1
)

credits_per_future_sem = st.sidebar.number_input(
    "Credits per future semester",
    min_value=1.0,
    value=20.0,
    step=1.0
)

target_cgpa = st.sidebar.number_input(
    "Target CGPA",
    min_value=0.0,
    max_value=10.0,
    value=8.0,
    step=0.1
)

total_degree_credits = st.sidebar.number_input(
    "Total degree credits",
    min_value=1.0,
    value=160.0,
    step=1.0
)

active_backlogs = st.sidebar.number_input(
    "Active backlogs",
    min_value=0,
    value=3
)

active_backlog_credits = st.sidebar.number_input(
    "Active backlog credits",
    min_value=0.0,
    value=10.0,
    step=1.0
)

expected_backlog_grade_point = st.sidebar.number_input(
    "Expected grade point after clearing backlogs",
    min_value=5.0,
    max_value=10.0,
    value=7.0,
    step=0.1
)

st.sidebar.header("Semester-wise Data")

sgpa_text = st.sidebar.text_input(
    "Enter SGPA values comma-separated",
    value="5.8,6.2,5.1,7.4"
)

credits_text = st.sidebar.text_input(
    "Enter credits comma-separated",
    value="20,20,20,20"
)

tab1, tab2, tab3, tab4 = st.tabs([
    "Future CGPA",
    "Target Planner",
    "Semester Analysis",
    "Backlog Impact"
])

with tab1:
    st.header("1. Simple Future CGPA Predictor")

    remaining_semesters = int(target_sem) - int(declared_sem)
    future_credits = remaining_semesters * credits_per_future_sem

    current_credit_points = current_cgpa * completed_credits
    future_credit_points = expected_future_sgpa * future_credits

    predicted_cgpa = (
        current_credit_points + future_credit_points
    ) / (
        completed_credits + future_credits
    )

    st.metric("Predicted CGPA", round(predicted_cgpa, 2))
    st.write("Future credits:", future_credits)
    st.write("Expected future average SGPA:", expected_future_sgpa)

with tab2:
    st.header("2. Target CGPA Planner")

    if total_degree_credits <= completed_credits:
        st.error("Total degree credits must be greater than completed credits.")
    else:
        remaining_credits = total_degree_credits - completed_credits
        current_credit_points = current_cgpa * completed_credits

        required_credit_points = (
            target_cgpa * total_degree_credits
        ) - current_credit_points

        required_avg_sgpa = required_credit_points / remaining_credits

        max_possible_cgpa = (
            current_credit_points + (10 * remaining_credits)
        ) / total_degree_credits

        st.metric("Required Future Average SGPA", round(required_avg_sgpa, 2))
        st.metric("Maximum Possible CGPA", round(max_possible_cgpa, 2))

        if required_avg_sgpa > 10:
            st.error("Target is mathematically impossible because required SGPA is above 10.")
        elif required_avg_sgpa >= 9:
            st.warning("Target is very difficult but possible with excellent performance.")
        elif required_avg_sgpa >= 8:
            st.info("Target is achievable with strong consistent performance.")
        else:
            st.success("Target is comfortably achievable.")

        scenario_sgpas = [6, 7, 8, 9, 10]
        scenario_results = []

        for sgpa in scenario_sgpas:
            final_cgpa = (
                current_credit_points + (sgpa * remaining_credits)
            ) / total_degree_credits

            scenario_results.append({
                "Future Average SGPA": sgpa,
                "Predicted Final CGPA": round(final_cgpa, 2)
            })

        scenario_df = pd.DataFrame(scenario_results)

        st.subheader("Future SGPA Scenario Comparison")
        st.dataframe(scenario_df)

        fig, ax = plt.subplots()
        ax.plot(
            scenario_df["Future Average SGPA"],
            scenario_df["Predicted Final CGPA"],
            marker="o",
            label="Predicted Final CGPA"
        )
        ax.axhline(
            y=target_cgpa,
            linestyle="--",
            label="Target CGPA"
        )
        ax.set_xlabel("Future Average SGPA")
        ax.set_ylabel("Predicted Final CGPA")
        ax.set_title("Future SGPA vs Predicted Final CGPA")
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)

with tab3:
    st.header("3. Advanced Semester-wise CGPA Analysis")

    try:
        sgpas = [float(x.strip()) for x in sgpa_text.split(",")]
        credits = [float(x.strip()) for x in credits_text.split(",")]

        if len(sgpas) != int(declared_sem):
            st.error("Number of SGPA values must match declared semesters.")
        elif len(credits) != int(declared_sem):
            st.error("Number of credit values must match declared semesters.")
        elif any(sgpa < 0 or sgpa > 10 for sgpa in sgpas):
            st.error("SGPA values must be between 0 and 10.")
        elif any(credit <= 0 for credit in credits):
            st.error("Credits must be greater than 0.")
        else:
            semesters = list(range(1, int(declared_sem) + 1))

            sem_df = pd.DataFrame({
                "Semester": semesters,
                "SGPA": sgpas,
                "Credits": credits
            })

            sem_df["Credit Points"] = sem_df["SGPA"] * sem_df["Credits"]
            sem_df["Cumulative Credits"] = sem_df["Credits"].cumsum()
            sem_df["Cumulative Credit Points"] = sem_df["Credit Points"].cumsum()

            sem_df["CGPA After Semester"] = (
                sem_df["Cumulative Credit Points"] / sem_df["Cumulative Credits"]
            ).round(2)

            st.dataframe(sem_df)

            fig, ax = plt.subplots()
            ax.plot(
                sem_df["Semester"],
                sem_df["CGPA After Semester"],
                marker="o"
            )
            ax.set_xlabel("Semester")
            ax.set_ylabel("CGPA")
            ax.set_title("CGPA Trend After Each Semester")
            ax.set_xticks(sem_df["Semester"])
            ax.grid(True)
            st.pyplot(fig)

            fig, ax = plt.subplots()
            ax.plot(
                sem_df["Semester"],
                sem_df["SGPA"],
                marker="o",
                label="SGPA"
            )
            ax.plot(
                sem_df["Semester"],
                sem_df["CGPA After Semester"],
                marker="o",
                label="CGPA"
            )
            ax.set_xlabel("Semester")
            ax.set_ylabel("Grade Point")
            ax.set_title("SGPA vs CGPA Trend")
            ax.set_xticks(sem_df["Semester"])
            ax.grid(True)
            ax.legend()
            st.pyplot(fig)

    except ValueError:
        st.error("Please enter valid comma-separated numbers.")

with tab4:
    st.header("4. Backlog Impact Analyzer")

    if active_backlog_credits == 0:
        st.success("You have no active backlog credits. No backlog impact to analyze.")
    else:
        current_credit_points = current_cgpa * completed_credits

        added_credit_points = active_backlog_credits * expected_backlog_grade_point

        improved_cgpa = (
            current_credit_points + added_credit_points
        ) / (
            completed_credits + active_backlog_credits
        )

        cgpa_improvement = improved_cgpa - current_cgpa

        st.metric("Improved CGPA After Clearing Backlogs", round(improved_cgpa, 2))
        st.metric("CGPA Improvement", round(cgpa_improvement, 2))

        grade_points = [5, 6, 7, 8, 9, 10]
        improved_cgpas = []

        for gp in grade_points:
            scenario_cgpa = (
                current_credit_points + (active_backlog_credits * gp)
            ) / (
                completed_credits + active_backlog_credits
            )
            improved_cgpas.append(round(scenario_cgpa, 2))

        backlog_df = pd.DataFrame({
            "Backlog Clearing Grade Point": grade_points,
            "Improved CGPA": improved_cgpas
        })

        st.dataframe(backlog_df)

        fig, ax = plt.subplots()
        ax.plot(
            backlog_df["Backlog Clearing Grade Point"],
            backlog_df["Improved CGPA"],
            marker="o"
        )
        ax.set_xlabel("Grade Point After Clearing Backlogs")
        ax.set_ylabel("Improved CGPA")
        ax.set_title("Backlog Clearing Impact on CGPA")
        ax.grid(True)
        st.pyplot(fig)
