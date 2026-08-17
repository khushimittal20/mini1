# Mini Project 1: AI Study Buddy (Day 2)

A single script that proves Python can talk to a real AI model. No agent
logic here on purpose -- just `input -> prompt -> AI response`.

## Run in Colab

```python
!pip install google-genai -q

import os
os.environ["GOOGLE_API_KEY"] = "your-gemini-api-key"

!python study_buddy.py
```

(Upload `study_buddy.py` to your Colab session first, or use `%%writefile`
to build it cell-by-cell.)

## Run locally

```bash
pip install google-genai
export GOOGLE_API_KEY="your-gemini-api-key"
python study_buddy.py
```

## What it does
Type a topic, choose `explain` (a simple explanation) or `quiz` (3 practice
questions), and Gemini responds accordingly.
