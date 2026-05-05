import streamlit as st
from textblob import TextBlob
import re
import nltk

# Download required data
nltk.download('punkt')

st.set_page_config(page_title="Sentiment Analysis", page_icon="😊")

st.title("🗣️ Customer Feedback Sentiment Analysis")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📌 About")
    st.write("This app analyzes customer feedback and classifies it as:")
    st.markdown("""
    - 😊 **Positive** (Score > 0.1)
    - 😐 **Neutral** (Score -0.1 to 0.1)
    - 😠 **Negative** (Score < -0.1)
    """)
    st.markdown("---")
    st.caption("Made with ❤️ using NLP")

# Main area
st.subheader("✍️ Enter your feedback below:")

def analyze_sentiment(text):
    # Clean text
    text = re.sub(r'[^\w\s]', '', text.lower())
    
    # Get sentiment
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    # Determine sentiment
    if polarity > 0.1:
        return "Positive", "😊", polarity, "green"
    elif polarity < -0.1:
        return "Negative", "😠", polarity, "red"
    else:
        return "Neutral", "😐", polarity, "gray"

# Text input
user_input = st.text_area("", height=100, placeholder="Example: This product is amazing! I love it.")

# Analyze button
if st.button("🔍 Analyze Sentiment", type="primary"):
    if user_input and user_input.strip():
        sentiment, emoji, score, color = analyze_sentiment(user_input)
        
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Sentiment", f"{sentiment} {emoji}")
        
        with col2:
            st.metric("Polarity Score", f"{score:.3f}", 
                     delta=f"{'Positive' if score > 0 else 'Negative' if score < 0 else 'Neutral'}")
        
        # Visual indicator
        st.progress((score + 1) / 2)
        
        # Color-coded message
        st.markdown(f"<h3 style='color:{color}; text-align:center;'>{sentiment} Feedback!</h3>", 
                   unsafe_allow_html=True)
        
        # Example feedback suggestions
        st.markdown("---")
        st.caption("💡 Try these examples:")
        st.caption("• Positive: 'Excellent quality, very happy with purchase'")
        st.caption("• Neutral: 'It's okay, nothing special'")
        st.caption("• Negative: 'Worst product ever, completely waste of money'")
    
    else:
        st.warning("⚠️ Please enter some feedback first!")

# Footer
st.markdown("---")
st.markdown("*Powered by TextBlob NLP Library*")