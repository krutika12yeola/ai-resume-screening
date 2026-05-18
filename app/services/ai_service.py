from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.utils.skills import skills

model=SentenceTransformer(
'paraphrase-MiniLM-L6-v2'
)

def check_match(resume,job):

    emb1=model.encode([resume])

    emb2=model.encode([job])

    score=cosine_similarity(
    emb1,
    emb2
    )[0][0]

    found=[]

    text=resume.lower()

    for s in skills:

        if s in text:
            found.append(s)

    return{

        "match_score":
        str(round(score*100,2))+"%",

        "skills_found":
        found
    }