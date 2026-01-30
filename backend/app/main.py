from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import re
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Interaction(BaseModel):
    text: str


@app.post("/analyze")
def analyze_interaction(data: Interaction):
    text_raw = data.text
    text = text_raw.lower()

    # ---------- PEOPLE / NAMES ----------
    name_patterns = re.findall(
        r"(dr\.?\s+[a-z]+|mr\.?\s+[a-z]+|ms\.?\s+[a-z]+|mrs\.?\s+[a-z]+|[A-Z][a-z]{2,})",
        text_raw,
        re.IGNORECASE
    )
    names = list(set([n.strip().title() for n in name_patterns]))
    people = ", ".join(names) if names else "Not mentioned"

    # ---------- DATE ----------
    if "today" in text:
        date = "Today"
    elif "yesterday" in text:
        date = "Yesterday"
    elif "tomorrow" in text:
        date = "Tomorrow"
    else:
        date_match = re.search(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", text)
        date = date_match.group() if date_match else "Not mentioned"

    # ---------- TIME (AM / PM PERFECTED) ----------
    time_match = re.search(
        r"\b\d{1,2}(:\d{2})?\s?(am|pm)\b|\b\d{1,2}\b",
        text
    )
    time = time_match.group() if time_match else "Not mentioned"

    # ---------- MATERIALS ----------
    material_keywords = {
        "Document": ["doc", "document", "file"],
        "PDF": ["pdf"],
        "Presentation": ["ppt", "presentation", "slides"],
        "Video": ["video", "recording"],
        "Audio": ["audio", "call", "voice"],
        "Samples": ["sample", "samples"],
        "Demo": ["demo", "demonstration"],
        "Brochure": ["brochure", "leaflet"],
        "Oral Discussion": ["discussed", "explained", "talked"],
        "Digital Content": ["email", "link", "website"]
    }

    materials = []
    material_source = set()

    for category, keys in material_keywords.items():
        for k in keys:
            if k in text:
                materials.append(category)
                if category in ["Video"]:
                    material_source.add("Video")
                elif category in ["Audio", "Oral Discussion"]:
                    material_source.add("Oral")
                else:
                    material_source.add("Written")

    materials = ", ".join(set(materials)) if materials else "Not mentioned"
    material_source = ", ".join(material_source) if material_source else "Not mentioned"

    # ---------- IMPORTANT TOPICS (MEANING-BASED) ----------
    topic_map = {
        "Pricing": ["price", "pricing", "cost"],
        "Dosage": ["dose", "dosage"],
        "Efficacy": ["effective", "efficacy", "result"],
        "Side Effects": ["side effect", "adverse"],
        "Launch": ["launch", "release"],
        "Follow Up": ["follow up", "next meeting"],
        "Availability": ["available", "supply"],
        "Regulatory": ["approval", "compliance"]
    }

    topics = []
    for topic, words in topic_map.items():
        if any(w in text for w in words):
            topics.append(topic)

    important_topics = ", ".join(topics) if topics else "General Discussion"

    # ---------- FINAL RESPONSE ----------
    return {
        "name": people,
        "date": date,
        "time": time,
        "summary": text_raw,
        "materials": materials,
        "materialSource": material_source,
        "importantTopics": important_topics
    }
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import spacy
import re
from typing import List

nlp = spacy.load("en_core_web_sm")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Interaction(BaseModel):
    text: str

# Keywords for materials & topics
MATERIAL_KEYWORDS = {
    "Document": ["doc", "document", "file"],
    "PDF": ["pdf"],
    "Presentation": ["ppt", "slides", "presentation"],
    "Video": ["video", "recording"],
    "Audio": ["audio", "call", "voice"],
    "Samples": ["sample", "samples"],
    "Demo": ["demo", "demonstration"],
    "Brochure": ["brochure", "leaflet"],
    "Oral Discussion": ["discussed", "explained", "talked"],
    "Digital Content": ["email", "link", "website"]
}

TOPIC_KEYWORDS = {
    "Pricing": ["price", "pricing", "cost"],
    "Dosage": ["dose", "dosage"],
    "Efficacy": ["effective", "efficacy", "result"],
    "Side Effects": ["side effect", "adverse"],
    "Launch": ["launch", "release"],
    "Follow Up": ["follow up", "next meeting"],
    "Availability": ["available", "supply"],
    "Regulatory": ["approval", "compliance"]
}

def extract_names(text):
    doc = nlp(text)
    names = [ent.text for ent in doc.ents if ent.label_ == "PERSON"]
    return names if names else ["Not mentioned"]

def extract_date_time(text):
    date = "Not mentioned"
    time = "Not mentioned"

    # date
    if "today" in text.lower():
        date = "Today"
    elif "yesterday" in text.lower():
        date = "Yesterday"
    elif "tomorrow" in text.lower():
        date = "Tomorrow"
    else:
        m = re.search(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", text)
        if m:
            date = m.group()

    # time
    m = re.search(r"\b\d{1,2}(:\d{2})?\s?(am|pm)\b", text.lower())
    if m:
        time = m.group()

    return date, time

def extract_materials(text):
    materials = []
    sources = set()
    sentences = re.split(r'[.!?]', text)
    for sent in sentences:
        sent_lower = sent.lower()
        for mat, keys in MATERIAL_KEYWORDS.items():
            if any(k in sent_lower for k in keys) and any(v in sent_lower for v in ["shared", "gave", "explained", "sent", "presented"]):
                materials.append(mat)
                if mat in ["Video"]:
                    sources.add("Video")
                elif mat in ["Audio", "Oral Discussion"]:
                    sources.add("Oral")
                else:
                    sources.add("Written")
    return list(set(materials)) or ["Not mentioned"], list(sources) or ["Not mentioned"]

def extract_topics(text):
    topics = []
    for topic, words in TOPIC_KEYWORDS.items():
        if any(w in text.lower() for w in words):
            topics.append(topic)
    return topics or ["General Discussion"]

@app.post("/analyze")
def analyze_interaction(data: Interaction):
    text = data.text
    names = extract_names(text)
    date, time = extract_date_time(text)
    materials, material_sources = extract_materials(text)
    topics = extract_topics(text)

    return {
        "names": names,
        "date": date,
        "time": time,
        "summary": text,
        "materials": materials,
        "materialSource": material_sources,
        "importantTopics": topics
    }
