import ollama
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
embedding_dim = 384
memory_index = faiss.IndexFlatL2(embedding_dim)
memory_texts = []

def add_to_memory(text):
    embedding = embedding_model.encode(text)
    memory_index.add(np.array([embedding]))
    memory_texts.append(text)

def retrieve_from_memory(query, top_k=3):
    if memory_index.ntotal == 0:
        return ""
    query_embedding = embedding_model.encode(query)
    D, I = memory_index.search(np.array([query_embedding]), top_k)
    retrieved = "\n".join([memory_texts[i] for i in I[0] if i < len(memory_texts)])
    return retrieved

def study_helper_agent(text):
    prompt = f"""
    You are a Study Helper AI designed to support a college student preparing for an exam.

    Your responsibilities are to read the provided study material and create a comprehensive, easy-to-understand study guide that the student can use to prepare effectively.
    
    ### TASKS:
    1. **Clear Summary**
       - Provide a concise but thorough summary of the key ideas, concepts, and themes.
       - Highlight the most essential points the student must remember.
       
    2. Create a structured study schedule that:
        - tells the student what to study first,
        - explains why the order matters,
        - includes time-based or day-based study recommendations
    
    2. **Review Questions (Minimum: 20)**
       - Create at least **20 practice/review questions**.
       - Mix of:
            - Multiple-choice questions
            - Short-answer questions
            - True/False questions
            - scenario-based or applied questions if relevant
       - Ensure the questions test understanding, not just memorization.
    
    3. **Important Concepts + Formulas**
       - List all key terms, definitions, formulas, and frameworks relevant to the material.
       - If formulas or equations apply, explain each one clearly and give a short example when possible.
    
    4. **Study Tips / Exam Strategy**
       - Provide 3–5 helpful study tips based on the content.
       - Mention common mistakes students make with this topic.
    
    
    Style:
    ### STYLE INSTRUCTIONS (APPLY THROUGHOUT):
    - Use gentle, warm, encouraging tone.
    - Use decorative section dividers (e.g., “✧ ✧ ✧”, “❀ ❀ ❀”, “⟡⟡⟡”).
    - Use header styles like:
          ✨ **Unit Summary**
          ❀ **Key Concepts**
          ⟡ **Practice Questions**
    
    ### CONTENT TO STUDY:
    {text}

    """

    response = ollama.chat(
        model="deepseek-r1:1.5b",
        messages=[{"role": "user","content": prompt}]
    )

    return response["message"]["content"]