import streamlit as st
import pandas as pd
import plotly.express as px
from modules.agreement import calculate_agreement
from modules.consensus import get_consensus
from modules.noise_detector import detect_noisy_labels
from modules.reliability import annotator_reliability
from modules.kappa import calculate_kappa
from modules.visualizations import agreement_matrix
from modules.risk import calculate_risk
from modules.ai_consensus import ai_prediction
from modules.conflicts import detect_conflicts
from modules.analytics import workforce_summary
from modules.health import dataset_health
st.title("Data Annotation Quality Auditor")
uploaded_file = st.file_uploader(
    "Upload Annotation CSV",
    type=["csv"])
if uploaded_file:
   df = pd.read_csv(
    uploaded_file,
    engine="python",
    on_bad_lines="skip")

else:
    st.stop()
agreement = calculate_agreement(df)
kappa = calculate_kappa(df)
col1, col2 = st.columns(2)
col1.metric("Agreement %", f"{agreement}%")
col2.metric("Cohen's Kappa", kappa)
df["consensus_label"] = df.apply(get_consensus, axis=1)
st.subheader("Consensus Labels")
st.dataframe(df)
noisy = detect_noisy_labels(df)
audit_df = pd.DataFrame(noisy)
st.subheader("Potential Noisy Records")
for item in noisy:
    st.warning(f"ID {item['id']} | {item['text']} | {item['labels']}")
st.subheader("Annotator Reliability")
scores = annotator_reliability(df)
annotator_columns = [
    col for col in df.columns
    if col.startswith("annotator")
]

st.sidebar.title("Audit Summary")
st.sidebar.metric("Records", len(df))
st.sidebar.metric("Noisy Labels", len(noisy))
st.subheader("Audit Report")
if len(audit_df) > 0:
    st.dataframe(audit_df)
csv = audit_df.to_csv(index=False)
st.download_button(
    label="Download Audit Report",
    data=csv,
    file_name="audit_report.csv",
    mime="text/csv")
st.subheader("Annotator Agreement Matrix")
matrix = agreement_matrix(df)
fig = px.imshow(matrix, text_auto=True, aspect="auto")
st.plotly_chart(fig)


risk = calculate_risk(df)
st.sidebar.metric("Dataset Risk %", risk)


predictions = df["text"].apply(ai_prediction)
df["ai_recommendation"] = predictions.apply(lambda x: x[0])
df["confidence"] = predictions.apply(lambda x: x[1])

st.subheader("AI Recommendations")
st.dataframe(df[["text", "consensus_label", "ai_recommendation", "confidence"]])

conflicts = detect_conflicts(df)
st.subheader("AI vs Human Review")
for item in conflicts:
    st.error(
        f"""
        ID {item['id']}
        Text: {item['text']}
        Human: {item['consensus']}
        AI: {item['ai']}
        """
    )

low_confidence = df[df["confidence"] < 40]
st.subheader("Needs Human Review")
st.dataframe(low_confidence)

summary = workforce_summary(scores)

st.subheader("Workforce Analytics")

st.success(
    f"Top Annotator: {summary['best']} "
    f"({summary['best_score']}%)")
st.warning(
    f"Needs Improvement: {summary['worst']} "
    f"({summary['worst_score']}%)")
health = dataset_health(
    agreement,risk)
st.sidebar.metric(
    "Dataset Health",
    f"{health}/100"
)