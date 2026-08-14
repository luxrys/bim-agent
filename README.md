# BIM Compliance Agent

An LLM-powered BIM compliance checking agent for IFC building models.

This project was developed as a technical prototype for the HKU AI+BIM Agent assessment.

---

## 1. Project Overview

This project implements an intelligent agent that can understand natural-language BIM inspection requests and automatically select the appropriate checking tool.

The system works with IFC building models and currently implements two basic checking rules:

1. Door Width Compliance Check
2. Door Opening Consistency Check

The project focuses on demonstrating the complete workflow:

Natural Language
→ LLM Agent
→ Tool Selection
→ IFC Data Extraction
→ Deterministic Rule Engine
→ Structured Result
→ Natural Language Explanation

---

## 2. Design Principle

A key design decision of this project is to separate LLM reasoning from deterministic BIM computation.

### LLM is responsible for:

- Understanding natural-language requests
- Identifying the user's intended BIM check
- Selecting the appropriate tool
- Explaining the checking results

### Python / Rule Engine is responsible for:

- Reading IFC models
- Extracting BIM properties
- Normalizing BIM data
- Performing numerical calculations
- Producing PASS / FAIL / UNKNOWN results

This separation reduces the risk of hallucination in numerical and compliance-related calculations.

---

## 3. System Architecture

```text
                    User
                     │
                     ▼
             Natural Language
                     │
                     ▼
              ┌─────────────┐
              │ LLM Agent   │
              │  DeepSeek   │
              └──────┬──────┘
                     │
              Tool Selection
                     │
          ┌──────────┴──────────┐
          │                     │
          ▼                     ▼
 Door Width Tool       Door Opening Tool
          │                     │
          └──────────┬──────────┘
                     ▼
                IFC Parser
                     │
                     ▼
             BIM Normalization
                     │
                     ▼
               Rule Engine
                     │
                     ▼
             Structured Result
                     │
                     ▼
              Agent Response