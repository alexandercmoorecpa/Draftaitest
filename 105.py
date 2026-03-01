import streamlit as st
from datetime import date
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

st.set_page_config(page_title="Estate Guardian", layout="wide")
st.title("🏰 Estate Guardian: Skip Probate Quest")
st.markdown("**Your mission:** Guide a family through revocable living trust planning, skip probate, and use smart tax planning.")

# Session state
if "step" not in st.session_state:
    st.session_state.step = 0
if "state" not in st.session_state:
    st.session_state.state = None
if "score" not in st.session_state:
    st.session_state.score = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}

states = ["Maryland", "Minnesota", "California", "Florida", "Pennsylvania"]

def next_step():
    st.session_state.step += 1
    st.rerun()

def prev_step():
    st.session_state.step -= 1
    st.rerun()

progress = min(st.session_state.step / 8, 1.0)
st.progress(progress)

# ==================== FLORAL PDF FUNCTION ====================
def generate_floral_pdf(session, today_str):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()

    flowables = []

    flowables.append(Paragraph("❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀", styles['Normal']))
    flowables.append(Paragraph("Estate Guardian Summary", styles['Title']))
    flowables.append(Paragraph("❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀", styles['Normal']))
    flowables.append(Spacer(1, 20))

    flowables.append(Paragraph(f"State: {session.state}", styles['Heading2']))
    flowables.append(Paragraph(f"Date: {today_str}", styles['Normal']))
    flowables.append(Spacer(1, 20))

    flowables.append(Paragraph("Tasks to be Taken & Forms to be Filed – Timeline", styles['Heading3']))
    flowables.append(Spacer(1, 12))

    flowables.append(Paragraph("<b>Phase 1: Now (While Alive) – Trust Creation</b>", styles['Normal']))
    flowables.append(Paragraph("• Draft and sign Revocable Living Trust Agreement", styles['Normal']))
    flowables.append(Paragraph("• Create Schedule of Assets", styles['Normal']))
    flowables.append(Paragraph("• Sign Pour-Over Will", styles['Normal']))
    flowables.append(Paragraph("• Transfer real estate and brokerage accounts into trust", styles['Normal']))
    flowables.append(Spacer(1, 12))

    flowables.append(Paragraph("<b>Phase 2: Upon Death</b>", styles['Normal']))
    flowables.append(Paragraph("• Personal Representative appointed by court", styles['Normal']))
    flowables.append(Paragraph("• Apply for Estate EIN (Form SS-4)", styles['Normal']))
    flowables.append(Paragraph("• File Form 56 (Decedent) with IRS", styles['Normal']))
    flowables.append(Paragraph("• File Form 56 (Estate) with IRS", styles['Normal']))
    flowables.append(Spacer(1, 12))

    flowables.append(Paragraph("<b>Phase 3: Post-Death Administration</b>", styles['Normal']))
    flowables.append(Paragraph("• File Final Form 1040 for decedent", styles['Normal']))
    flowables.append(Paragraph("• File Form 1041 yearly if estate has > $600 gross income", styles['Normal']))
    flowables.append(Paragraph("• File Form 706 if estate exceeds federal exemption", styles['Normal']))
    flowables.append(Spacer(1, 12))

    flowables.append(Paragraph("<b>Phase 4: Final Resolution</b>", styles['Normal']))
    flowables.append(Paragraph("• Distribute remaining assets to beneficiaries", styles['Normal']))
    flowables.append(Paragraph("• File final Form 56 (termination of fiduciary duty)", styles['Normal']))
    flowables.append(Spacer(1, 20))

    flowables.append(Paragraph("❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀", styles['Normal']))
    flowables.append(Paragraph("Thank you for protecting the family's legacy.", styles['Normal']))
    flowables.append(Paragraph("❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀ ❀", styles['Normal']))

    doc.build(flowables)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return BytesIO(pdf_bytes)


# ==================== MAIN GAME ====================
if st.session_state.step == 0:
    st.header("Welcome, Guardian!")
    st.write("Guide a family through revocable living trust planning to skip probate and minimize taxes.")
    
elif st.session_state.step == 1:
    st.header("Step 1: Choose Your State")
    selected_state = st.selectbox("Which state does the family live in?", ["Select a state"] + states)
    if selected_state != "Select a state":
        st.session_state.state = selected_state

elif st.session_state.step == 2:
    st.header("Step 2: Assess the Situation")
    st.write(f"Family lives in **{st.session_state.state}**.")
    will = st.radio("Do they currently have a will?", ["Yes", "No", "I don't know"], key="will")
    house = st.radio("Do they own real estate?", ["Yes", "No", "I don't know"], key="house")
    st.session_state.answers["will"] = will
    st.session_state.answers["house"] = house

elif st.session_state.step == 3:
    st.header("Step 3: The Power of a Revocable Living Trust")
    st.write("A revocable living trust lets the person control assets while alive and transfer them directly to beneficiaries **without probate**.")
    
    st.info("""**How does this help with assets in the trust?**
You must retitle assets into the trust’s name (e.g., “John Smith, Trustee of the John Smith Revocable Living Trust dated 02/26/2026”).

While you are alive, you remain the trustee and beneficiary, so you keep full control. Upon your death, assets pass directly to the beneficiaries you named — **no probate needed**.""")
    
    st.info("""**How does the trust agreement create legal rights?**
The signed trust document is a binding legal contract. It names:
- You as the current trustee and beneficiary
- Successor trustees (who take over after you)
- Exact beneficiaries and instructions for distribution

This document gives the legal authority for assets to pass directly to your loved ones without court involvement.""")

elif st.session_state.step == 4:
    st.header("Step 4: Smart Tax Planning")
    st.write("Good estate planning also saves taxes.")
    
    st.subheader("Federal Estate Tax")
    st.write("Current exemption is about $13.99 million per person (2025). Above this, estate tax can reach 40%.")
    
    st.subheader("Form 1041 Filing Requirements")
    st.write("**While the grantor is alive:** The revocable trust is a 'grantor trust'. All income (including large dividends) is reported on the grantor’s personal Form 1040. **No separate Form 1041 is required.**")
    st.write("**After the grantor’s death:** The trust becomes irrevocable and must file Form 1041 if gross income is $600 or more per year.")
    
    st.subheader(f"{st.session_state.state} Tax Notes")
    if st.session_state.state == "Maryland":
        st.write("Maryland has its own estate tax starting at $5 million.")
    elif st.session_state.state == "Minnesota":
        st.write("Minnesota has estate tax starting at $3 million.")
    elif st.session_state.state in ["California", "Florida"]:
        st.write("No state estate or inheritance tax — very tax-friendly.")
    elif st.session_state.state == "Pennsylvania":
        st.write("**Pennsylvania Inheritance Tax (no exemption threshold):**")
        st.write("• 0% to spouse")
        st.write("• 4.5% to children/grandchildren")
        st.write("• 12% to siblings")
        st.write("• 15% to all others")

    choice = st.radio("Best tax planning move?", [
        "Use annual gifting + revocable trust (Best)",
        "Only focus on the trust",
        "I don't know yet"
    ], key="tax_choice")

elif st.session_state.step == 5:
    st.header("Step 5: Your Action Plan")
    st.write("Here is what the family should do:")
    st.write("1. Create and sign a Revocable Living Trust")
    st.write("2. Transfer assets into the trust (funding)")
    st.write("3. Create a Pour-Over Will")
    st.write("4. Use annual gifting strategy")
    st.write("5. Review the plan every 2–3 years")

elif st.session_state.step == 6:
    st.header("🎉 Quest Complete!")
    st.success(f"You successfully helped the family skip probate and plan taxes wisely!")
    st.write(f"**Final Score:** {st.session_state.score} Estate Guardian Points")

    if st.button("Generate Beautiful Floral Summary PDF", type="primary", key="floral_btn"):
        pdf_buffer = generate_floral_pdf(st.session_state, date.today().strftime("%B %d, %Y"))
        st.download_button(
            label="Download Floral Summary PDF",
            data=pdf_buffer,
            file_name=f"Estate_Guardian_Summary_{date.today().strftime('%B_%d_%Y')}.pdf",
            mime="application/pdf"
        )

    st.balloons()

# ==================== SINGLE NAVIGATION (Only one Next button) ====================
col1, col2 = st.columns([1, 1])
with col1:
    if st.session_state.step > 0:
        if st.button("← Previous", key=f"prev_{st.session_state.step}"):
            prev_step()
with col2:
    if st.session_state.step < 6:
        if st.button("Next →", key=f"next_{st.session_state.step}"):
            next_step()