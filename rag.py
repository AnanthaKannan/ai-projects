import os, glob, json
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

CHAT_MODEL = "gemini-3.5-flash-lite"       # use the model name that works for you
EMBED_MODEL = "gemini-embedding-001"  # check the current name in the docs
CHUNK_SIZE = 800    # characters per chunk
OVERLAP = 150       # shared characters between neighbouring chunks
TOP_K = 4           # how many chunks to retrieve


def read_file(path):
    if path.lower().endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join(p.extract_text() or "" for p in reader.pages)
    with open(path, encoding="utf-8") as f:
        return f.read()


def chunk_text(text):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + CHUNK_SIZE])
        start += CHUNK_SIZE - OVERLAP
    return chunks


def embed(texts, task_type):
    print(f"Embedding {texts} texts...")
    vectors = []
    for i in range(0, len(texts), 50):          # small batches
        result = client.models.embed_content(
            model=EMBED_MODEL,
            contents=texts[i:i + 50],
            config=types.EmbedContentConfig(task_type=task_type),
        )
        vectors.extend(e.values for e in result.embeddings)
    arr = np.array(vectors, dtype=np.float32)
    return arr / np.linalg.norm(arr, axis=1, keepdims=True)   # normalize


def build_index():
    meta = []
    for path in glob.glob("docs/*"):
        text = read_file(path)
        for chunk in chunk_text(text):
            if chunk.strip():
                meta.append({"source": os.path.basename(path), "text": chunk})
    print(f"Embedding {len(meta)} chunks...")
    vectors = embed([m["text"] for m in meta], "RETRIEVAL_DOCUMENT")
    np.save("vectors.npy", vectors)
    with open("meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f)
    return vectors, meta


def load_index():
    if os.path.exists("vectors.npy") and os.path.exists("meta.json"):
        with open("meta.json", encoding="utf-8") as f:
            return np.load("vectors.npy"), json.load(f)
    return build_index()


vectors, meta = load_index()   # delete vectors.npy and meta.json to re-index


def ask(question):
    q = embed([question], "RETRIEVAL_QUERY")[0]
    scores = vectors @ q                       # cosine similarity
    top = np.argsort(scores)[::-1][:TOP_K]

    print("\nRetrieved:")
    for i in top:
        print(f"  {scores[i]:.3f}  {meta[i]['source']}: {meta[i]['text'][:60]!r}")

    context = "\n\n".join(
        f"[{n + 1}] (from {meta[i]['source']})\n{meta[i]['text']}"
        for n, i in enumerate(top)
    )
    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=f"Context:\n{context}\n\nQuestion: {question}",
        config=types.GenerateContentConfig(
            system_instruction=(
                "Answer using ONLY the context provided. "
                "Cite the chunk numbers you used, like [1]. "
                "If the answer is not in the context, say "
                "'I couldn't find that in the documents.'"
            ),
            temperature=0,
        ),
    )
    return response.text


print("Ask about your documents. Type 'exit' to quit.\n")
while True:
    q = input("You: ").strip()
    if q.lower() in {"exit", "quit"}:
        break
    if q:
        print("\nAI:", ask(q), "\n")