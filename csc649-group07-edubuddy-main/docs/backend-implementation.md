
# Backend Implementation

## 1. Backend Overview
The backend handles user questions, retrieves relevant information from the academic support dataset, and generates responses using the OpenAI API.

## 2. Dataset Loading
The `data_loader.py` module reads the academic support Q&A dataset from a CSV file. It extracts the questions, answers and references, removes unnecessary whitespace, and skips rows with missing questions or answers.

## 3. Answer Retrieval
The `retrieval.py` module uses the SequenceMatcher algorithm to find questions in the dataset that are similar to the user's input.

The retrieval process includes:
- Converting text to lowercase.
- Removing punctuation.
- Comparing the user's question with dataset questions.
- Selecting the question with the highest similarity score.
- Returning a match only when the similarity score is at least 0.70.
- Returning the matched question, answer, reference and similarity score.

## 4. AI Model Integration
The `model.py` module connects the chatbot to the OpenAI API using the OpenAI Python SDK.

The implementation includes:

- Loading the API key from the `.env` file using `python-dotenv`.
- Initializing the OpenAI client.
- Using the GPT-4.1-mini model to generate responses.
- Building prompts using the `build_prompt()` function from `prompts.py`.
- Sending the prompt to the OpenAI Responses API.
- Returning the generated response as text.
- Handling API errors by displaying a fallback message when the service is unavailable.

The API key is stored in the environment file and is not included directly in the source code.

## 5. Prompt Template
The `prompts.py` module contains the `build_prompt()` function, which creates instructions for the OpenAI model based on the retrieved dataset information.

The prompt template handles two situations:

**1. When no relevant dataset match is found**

- Provides general instructions for the Academic Support Chatbot.
- Restricts responses to academic-related topics.
- Politely declines questions outside the academic support domain.
- Instructs the chatbot not to claim that information comes from the custom dataset.
- Encourages the chatbot to be honest when uncertain.

**2. When a relevant dataset match is found**

- Uses the retrieved dataset information as the primary source.
- Includes the retrieved question, dataset answer and reference in the prompt.
- Allows the chatbot to explain information in clearer and more natural language.
- Instructs the chatbot not to invent facts or change the original meaning.
- Requires the chatbot to acknowledge when the dataset does not provide enough information.

## 6. Chatbot Processing
The `chatbot.py` module connects the answer retrieval and AI response generation components.

The chatbot processing flow consists of the following steps:

1. The `chatbot_response()` function receives the user's question.
2. The `retrieve_answer()` function searches the dataset for the most similar question and retrieves the corresponding answer.
3. The `generate_response()` function sends the user's question and retrieved dataset information to the OpenAI API.
4. If the OpenAI API is unavailable, the chatbot uses the retrieved dataset answer as a fallback, if a matching answer is available.
5. The generated or fallback response is returned to the user.

The module also includes a command-line interface that allows users to interact with the chatbot by entering questions. Users can type `exit` to end the conversation.

## 7. Backend Processing Flow
The backend processes user questions through the following components:

1. `chatbot.py` receives the user's question.
2. `data_loader.py` loads the academic support dataset.
3. `retrieval.py` searches for the most similar question in the dataset.
4. `prompts.py` builds a prompt based on the retrieved information.
5. `model.py` sends the prompt to the OpenAI API.
6. The chatbot returns the generated response or uses the dataset answer as a fallback if the API is unavailable and a matching answer exists.
