# EduBuddy – Academic Support Chatbot

EduBuddy is an AI-powered academic support chatbot developed for CSC649. It aims to assist students with common academic needs, including referencing, academic writing, study tips, assignment guidance, learning tools, and basic Computer Science concepts.

The system combines a CSV-based question-and-answer dataset, a Python retrieval mechanism, and the OpenAI API to provide relevant and natural-language responses.

## Team Members

| Name | GitHub Username | Role |
|---|---|---|
| Nur Farha Najwa | @farhanajwa0510 | Project Leader & Domain Specialist |
| Nor Ameera Assakinah | @ameerajamil | Frontend Developer & Domain Specialist |
| Nurizzati Elyana | @izzatielyana | Backend Developer, Model Integrator & Domain Specialist |

## Domain and Dataset

- **Domain:** Education / Academic Support
- **Dataset format:** CSV (`.csv`)
- **Dataset size:** 30 question-and-answer pairs
- **Dataset location:** `data/academic_support_chatbot_dataset.csv`
- **Data sources:** Educational websites and online academic resources.

The dataset contains questions, corresponding answers, and references. It serves as the knowledge source for retrieving relevant information when users submit questions.

## System Architecture

EduBuddy follows a retrieval-augmented generation workflow.

```mermaid
flowchart TD
    A[User submits a question] --> B[Streamlit Frontend]
    B --> C[Chatbot Controller]
    C --> D[Question Retrieval]
    D --> E[CSV Dataset]
    E --> D
    D --> F{Relevant match found?}
    F -->|Yes| G[Retrieved Q&A]
    F -->|No| H[No retrieved information]
    G --> I[Prompt Construction]
    H --> I
    I --> J[OpenAI GPT-4.1 mini]
    J --> K[Generated Response]
    K --> B
    B --> L[Display Response to User]
```

### Main Components

| Component | Description |
|---|---|
| Streamlit Frontend (`app/app.py`) | Provides the chatbot interface and manages user interactions. |
| Chatbot Controller (`src/chatbot.py`) | Coordinates retrieval and response generation. |
| Data Loader (`src/data_loader.py`) | Loads question-and-answer records from the CSV dataset. |
| Retrieval (`src/retrieval.py`) | Finds the most similar dataset question using Python's `SequenceMatcher`. |
| Prompt Engineering (`src/prompts.py`) | Constructs prompts using retrieved information and domain-specific instructions. |
| Language Model (`src/model.py`) | Connects to OpenAI GPT-4.1 mini to generate responses. |

## Model and Technologies

- **API Provider:** OpenAI
- **Model:** GPT-4.1 mini (`gpt-4.1-mini`)
- **Integration:** OpenAI Python SDK
- **Frontend Framework:** Streamlit
- **Programming Language:** Python
- **Dataset:** CSV

### Retrieval and Response Generation

1. The user submits a question through the Streamlit interface.
2. The retrieval component compares the question against questions stored in the CSV dataset.
3. Python's `SequenceMatcher` calculates similarity scores.
4. A similarity threshold of 0.70 is used to determine whether a relevant match is found.
5. The retrieved question, answer, and reference are passed into the prompt when a match is available.
6. OpenAI GPT-4.1 mini generates a natural-language response based on the prompt instructions.
7. The response is displayed through the Streamlit interface.

When no relevant dataset match is found, the chatbot follows its domain-specific prompt instructions rather than treating an unrelated dataset entry as a relevant answer.

## Installation and Setup

### Prerequisites

- Python installed
- Git
- OpenAI API key

### 1. Clone the repository

```bash
git clone https://github.com/farhanajwa0510/csc649-group07-academic_support_chatbot.git
```

### 2. Navigate to the project directory

```bash
cd csc649-group07-academic_support_chatbot
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the environment variable

Create a `.env` file in the project root directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

Do not upload or commit your `.env` file to GitHub.

### 5. Run the chatbot

To run the command-line version:

```bash
python -m src.chatbot
```

To launch the Streamlit application:

```bash
streamlit run app/app.py
```

Open the local URL displayed in the terminal to access EduBuddy.

## Testing

The chatbot was tested through its Streamlit interface using different types of questions.

Testing scenarios included:

- Academic questions within the chatbot's domain.
- Follow-up questions.
- Questions outside the academic support domain.
- Questions involving information not available in the dataset.
- Chat history and new conversation functionality.

The tested scenarios passed during functional testing.

## Limitations

- The dataset contains a limited number of 30 question-and-answer pairs.
- Retrieval uses character-based similarity rather than embedding-based semantic search.
- Questions with different wording may not always retrieve the most relevant dataset entry.
- The chatbot depends on an active internet connection and a valid OpenAI API key.
- Generated responses may contain inaccuracies and should be checked against reliable academic sources.
- EduBuddy is designed for academic support and is not intended to replace lecturers or professional academic guidance.

## Demonstration

Screenshots and demonstration video: To be added.

## Generative AI Declaration

ChatGPT was used to assist with generating recommendations for questions to be included in the academic support dataset.

