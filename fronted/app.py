import streamlit as st  
import requests
import ast
be_url="https://ai-interview-chatbot-1-9weh.onrender.com"
st.title("Interview Prepartion Helper Bot")
with st.form("Details"):
    

    Topic=st.text_input("Enter Language-Topic:-")
    level=st.selectbox("Enter Language_Topic:-",["Easy","Medium","Advanced"])
    ways=st.multiselect("choose any of below:",["MCQS","Theory Questions","Coding Questions"])
    
    submit = st.form_submit_button("Generate")
    if submit:
        prompt = f"""
        You are an expert interview preparation assistant.

        Your task is to generate HIGH-QUALITY, exam-ready interview notes.

        STRICT RULES:
        - Use clear headings with proper spacing
        - Use bullet points (no long paragraphs)
        - Keep explanations short, simple, and easy to revise
        - Do NOT repeat content
        - Focus on interview relevance only
        - Make it structured like study notes

        CONTENT TO INCLUDE:

        1. Concept Explanation (simple and crisp)
        2. Key Important Points
        3. Common Interview Questions (with answers)
        4. Practical Real-world Examples
        5. Coding Questions (only if selected: {ways})
        6. Multiple Choice Questions (only if selected: {ways})

        INPUT:
        Topic: {Topic}
        Difficulty Level: {level}
        Format Required: {ways}

        OUTPUT FORMAT:
        - Clean headings
        - Bullet points only
        - Well separated sections
        - Revision-friendly notes
        """
        
        response=requests.post(f"{be_url}/generate",json={"prompt":prompt})
        st.write(response.status_code)
        if response.status_code == 200:
            res = response.json()  
            st.subheader(f"📘 Preparation Content: {Topic}")
            content = res["content"]
            content = content.replace("\n\n", "\n\n---\n\n")
            st.markdown(content)
        else:
            st.error(response.text)
       
                
            
            
            
      
            
       
        
