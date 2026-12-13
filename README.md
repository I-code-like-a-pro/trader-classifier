# Project 1: Trader message classifier

Given a trader's message in English or Nigerian Pidgin, predict `sale`, `expense` or `other`.

## Run
    python train.py

## Your tasks (in order)
1. **Data.** Grow `data.csv` to at least 300 rows, balanced across the three labels. Include hard cases: "customer buy..." (a sale), "I buy..." (an expense), credit, typos, amounts such as 45k, and Pidgin. No real people's private data.
2. **Features.** In `candidates()`, compare word counts with TF-IDF, single words with word pairs, and words with character n-grams.
3. **Models.** Add Naive Bayes and a linear SVM next to logistic regression.
4. **Error analysis.** Print a confusion matrix and the wrong predictions. Write down the three most common kinds of mistake.
5. **Final test.** Choose one model using cross-validation only. Then run it once on the test set.
6. **Serve it.** A FastAPI `/classify` endpoint that returns the label and the confidence, saying "not sure" below a threshold you justify.
7. **Write it up.** Replace this file with: the problem, the data, a results table, the mistakes and what you would do next.

## Rules
- Never tune on the test set.
- Every number in the write-up comes from a run you made.

## Done when
- The macro F1 beats the baseline by a wide margin, and you can explain why.
- Someone else can clone the folder and reproduce your numbers.
