\# OfferLens

Live demo: https://offerlens-fxhbl8dbbhanjyieunayvn.streamlit.app (try it with sample_offer_letter.pdf from this repo)



An AI assistant that helps freshers in India understand their job offer letters.

Upload a PDF and OfferLens finds the risky clauses, explains them in simple English,

links them to the Indian Contract Act using RAG, and estimates the monthly in-hand salary.



> Not legal or tax advice. Always read your full letter and ask HR when unsure.



\## What it does



\- Reads an offer letter PDF and hides emails, phone numbers, PAN and Aadhaar numbers

\- Finds bond, notice period, clawback, probation, restriction and salary clauses

\- Explains each clause in simple English, with a risk level and a question to ask HR

\- Uses RAG to retrieve Indian Contract Act sections (27 and 74) and adds a plain-language law note with its source

\- Says "not sure" when no source applies

\- Estimates monthly in-hand pay (PF, professional tax and new-regime income tax, FY 2026-27)



\## How it works



1\. \*\*Extract:\*\* pdfplumber reads the text, and regex patterns mask personal data and find clauses

2\. \*\*Retrieve:\*\* Gemini embeddings find the most relevant legal sections for each clause type (NumPy cosine similarity)

3\. \*\*Generate:\*\* a prompt with the clauses and retrieved sources asks Gemini for structured JSON (type, meaning, risk, question for HR, law note, source)

4\. \*\*Calculate:\*\* plain Python estimates in-hand salary, so the numbers do not come from the LLM



\## Tech stack



Python, Streamlit, pdfplumber, Google Gemini API (free tier), NumPy



\## Run locally (Windows)



```

git clone https://github.com/lochan9207/OfferLens.git

cd OfferLens

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

setx GEMINI\_API\_KEY "your-key-here"

streamlit run app.py

```



Get a free key from Google AI Studio. After `setx`, open a new terminal. Never commit your key.



\## Evaluation



`python eval\_clauses.py` runs the clause finder and the CTC reader on 20 sample letters.



| Run | Clause recall | Clause precision | CTC and variable pay read correctly |

|---|---|---|---|

| Before fixes | 94% | 100% | 6 of 7 |

| After fixes | 100% | 100% | 7 of 7 |



These 20 letters were written by me and the patterns were tuned on the same set, so treat this as a self-check.

A holdout test on real sample letters: TODO.



\## Limitations



\- RAG covers only Sections 27 and 74 of the Indian Contract Act so far

\- The clause finder is keyword-based, so unusual wording can be missed

\- The LLM can be wrong or vary between runs, so always check the source shown

\- The salary estimate is simplified: no gratuity, insurance or marginal relief, and professional tax depends on the state

\- Scanned PDFs are not supported (no OCR)

\- Free-tier prompts may be used by Google, so do not upload real personal letters



\## Next steps



\- Add more sources (Section 73, labour law notes)

\- Compare two offers side by side

\- Test on real letters and report the accuracy

\- Deploy on Streamlit Community Cloud

