# AI logic
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.faq_data import faqs
model=SentenceTransformer('all-MiniLM-L6-v2')
faq_questions=[faq ["question"] for faq in faqs]
faq_embeddings=model.encode(faq_questions)

def get_best_answer(user_question:str):
    user_embedding=model.encode([user_question])
    similarities= cosine_similarity( user_embedding,faq_embeddings)

    best_match_index=similarities.argmax()
    confidence=similarities[0][best_match_index]
    if confidence>0.6:
       return faqs[best_match_index]["answer"], confidence
    else:
        return "I am sorry,I will forward this to human support",confidence
    