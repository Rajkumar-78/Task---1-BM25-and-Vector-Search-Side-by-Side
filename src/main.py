from src.retrieval import Retrieval, hit_at_k, print_table

QUESTIONS = [
 ("What is the exact WFH policy code HR-WFH-2024?", "c01"),
 ("How many calendar days is the standard notice period?", "c02"),
 ("Which policy code covers paid sick leave LEAVE-SL-07?", "c04"),
 ("What is the annual leave entitlement of 18 days?", "c03"),
 ("What is the minimum password length of 12 characters?", "c08"),
 ("What expense amount INR 25,000 needs department head approval?", "c11"),
 ("Can staff work remotely for part of the week?", "c01"),
 ("How long must a confirmed employee work before leaving?", "c02"),
 ("What time off is available when an employee is unwell?", "c04"),
 ("Can workers change their daily start and finish times?", "c09"),
 ("What support helps employees pay for medical treatment?", "c10"),
 ("What time away from work is available to a new parent?", "c12"),
]

def main():
    engine = Retrieval()
    rows=[]
    bm_hits=vec_hits=0
    for q, expected in QUESTIONS:
        b=engine.bm25_search(q,3); v=engine.vector_search(q,3)
        bh=hit_at_k(b,expected,engine.chunks); vh=hit_at_k(v,expected,engine.chunks)
        bm_hits += bh; vec_hits += vh
        rows.append((q, "Yes" if bh else "No", "Yes" if vh else "No"))
    print_table(("Question","BM25 hit","Vector hit"), rows)
    print(f"\nHit@3: BM25 {bm_hits/len(QUESTIONS):.2f} | Vector {vec_hits/len(QUESTIONS):.2f}")
    print("\nBM25 wins when a question contains exact policy codes, names, or numbers.")
    print("Vector search wins when the question uses different words from the source text.")
    print("BM25 is precise for rare terms but can miss paraphrases and synonyms.")
    print("Vector search understands meaning better but may rank similar, non-exact chunks.")
if __name__ == "__main__": main()
