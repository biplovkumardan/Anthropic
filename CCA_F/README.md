# Claude Certified Architect - Foundations: Prep Exercises

This folder contains three introductory notebooks for practicing the core concepts used in Claude API applications: creating an API client, sending chat messages, preserving conversation history, and building an interactive chatbot. The notebooks currently use the Groq Python SDK with `openai/gpt-oss-120b`; the request structure demonstrates the same chat-completion concepts as an Anthropic-style architecture preparation exercise.

## Prerequisites

- Python and Jupyter Notebook or VS Code with Jupyter support
- A Groq API key
- A `.env` file in this folder containing:

  ```env
  GROQ_API_KEY=your_api_key_here
  ```

- Install the required Python packages:

  ```bash
  pip install groq python-dotenv
  ```

Keep API keys outside notebook source code and never commit the `.env` file to version control.

## How the Notebooks Work

The notebooks follow the same basic flow:

1. Install and import required packages.
2. Load `GROQ_API_KEY` from the environment with `python-dotenv`.
3. Create a Groq API client.
4. Send a list of role-based messages to a chat model.
5. Read the generated response from `choices[0].message.content`.

The `role` values identify who produced each message:

- `system`: optional high-level instructions that control the assistant's behavior.
- `user`: a question or instruction from the human.
- `assistant`: a previously generated response from the model.

---

## 001 - Making a Request

**Notebook:** [001_Making a request.ipynb](./001_Making%20a%20request.ipynb)

### Purpose

This notebook introduces the smallest working LLM request. It teaches the required setup, API authentication, model selection, and extraction of the model's text response.

### Major Code

#### 1. Install dependencies

The notebook installs `groq`, the SDK used to call the chat-completion API, and `python-dotenv`, which loads environment variables from a `.env` file.

#### 2. Load environment variables

```python
from dotenv import load_dotenv

load_dotenv()
```

`load_dotenv()` reads `.env` and makes variables such as `GROQ_API_KEY` available through `os.environ`.

#### 3. Create the API client

```python
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
```

The client is the reusable object used to communicate with the model service. The notebook also obtains API credentials without placing the key directly in source code.

#### 4. Send a chat-completion request

The request contains a system message and a user message:

- `system`: tells the assistant that it should behave as a helpful assistant.
- `user`: asks the assistant to write another sentence.

```python
chat_completion = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write another sentence."},
    ],
    model="openai/gpt-oss-120b",
)
```

#### 5. Display the answer

```python
print(chat_completion.choices[0].message.content)
```

The response is stored in a structured object. The model-generated text is the content of the first choice in `choices`.

### Important Concepts

- **API client:** A configured SDK object used for API calls.
- **System message:** Sets general behavior or a shared instruction context.
- **User message:** Provides the direct prompt.
- **Model ID:** Identifies which language model should process the request.
- **Response extraction:** The useful text is not the entire API object; it is found in `choices[0].message.content`.
- **Model discovery:** The final cell calls `client.models.list()` to show available models and their properties.

---

## 002 - Multi-Turn Conversation

**Notebook:** [002_Multi-Turn Conversation.ipynb](./002_Multi-Turn%20Conversation.ipynb)

### Purpose

This notebook demonstrates stateful conversation management by storing user and assistant messages and sending the full message history with each new model request.

### Major Code

#### 1. Initialize conversation helpers

Three small functions keep the conversation data in a consistent format:

```python
def add_user_message(messages, content):
    messages.append({"role": "user", "content": content})

def add_assistant_message(messages, content):
    messages.append({"role": "assistant", "content": content})

def chat(messages):
    chat_completion = client.chat.completions.create(
        messages=messages,
        max_tokens=1000,
        model="openai/gpt-oss-120b",
    )
    return chat_completion.choices[0].message.content
```

`chat()` sends the complete `messages` list rather than only the latest prompt. The `max_tokens` parameter limits the maximum size of the model's generated response.

#### 2. Begin with an empty message list

```python
messages = []
```

This list is the application's conversation memory. A separate variable is not required for the previous answer because it is added to this list.

#### 3. Add the initial question

The user's input is converted into a role-based dictionary and appended:

```python
add_user_message(messages, user_input)
```

#### 4. Generate and retain the assistant response

After `chat(messages)` returns the answer, the answer is appended with the `assistant` role:

```python
add_assistant_message(messages, assistant_response)
```

This is essential because the follow-up request should include the assistant's previous answer as context.

#### 5. Send a follow-up question

The follow-up user message is appended and `chat(messages)` is called again. The request now contains the complete exchange.

### Important Concepts

- **Conversation memory:** The `messages` list retains earlier turns.
- **Role alternation:** Conversation history records who said each message.
- **Context window:** The model receives prior messages, allowing it to understand references in a follow-up.
- **Not automatic memory:** The model does not automatically remember earlier calls. The application must send prior turns again.
- **Growing history:** The message list grows after every turn and can eventually reach model limits, so real applications may summarize or truncate older messages.

### Example Flow

```text
User: <initial question>
Assistant: <answer>
User: <follow-up question>
Assistant: <answer using the earlier context>
```

---

## 003 - Chat Exercise

**Notebook:** [003_Chat_Exercise.ipynb](./003_Chat_Exercise.ipynb)

### Purpose

This notebook combines the earlier request and conversation concepts into a repeatable interactive chatbot loop.

### Major Code

#### 1. Create the client and helper functions

The notebook loads the environment, creates the Groq client, and reuses helper functions for:

- adding user messages
- adding assistant messages
- calling the chat-completion API

This separation keeps message format and API calls out of the interactive loop.

#### 2. Start an empty conversation

```python
messages = []
```

The list stores the complete chat history during the notebook session.

#### 3. Repeat until the user exits

```python
while True:
    user_input = input("> ")
```

`while True` creates an ongoing chat loop. On each iteration, the notebook asks for another prompt.

#### 4. Support exit commands

```python
if user_input.lower() in ["exit", "quit"]:
    print("Exiting the chatbot. Goodbye!")
    break
```

Typing `exit` or `quit` ends the loop. `break` stops the nearest loop and prevents another API call.

#### 5. Process every normal prompt

For a normal prompt, the notebook:

1. Appends the user's message.
2. Calls `chat(messages)` with the full history.
3. Appends the model's answer as an assistant message.
4. Prints the answer.
5. Returns to the top of the loop for the next prompt.

### Important Concepts

- **Interactive I/O:** `input()` collects each user prompt.
- **Application loop:** `while True` keeps the chatbot active.
- **Message history:** The shared `messages` list gives later answers access to earlier turns.
- **Exit control:** Normalizing input with `lower()` makes `EXIT`, `Exit`, `quit`, and `QUIT` work consistently.
- **Request lifecycle:** Each turn is a separate API request, but the previous conversation is included as context.

---

## Learning Path

Study and run the notebooks in order:

1. **001:** Learn how to create a client and make one chat-completion request.
2. **002:** Learn how to retain two turns using a shared message list.
3. **003:** Learn how to turn the message pattern into a continuous interactive chatbot.

The main distinction between the notebooks is scope:

| Notebook | One request | Conversation history | Interactive loop |
|---|---:|---:|---:|
| 001 - Making a Request | Yes | No | No |
| 002 - Multi-Turn Conversation | One request per turn | Yes | Two-turn example |
| 003 - Chat Exercise | One request per turn | Yes | Continuous |