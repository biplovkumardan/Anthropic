# Claude Certified Architect - Foundations: Prep Exercises

This folder contains seven introductory notebooks for practicing core concepts used in LLM applications: creating an API client, sending chat messages, preserving conversation history, building an interactive chatbot, using system prompts and temperature, streaming responses, and requesting structured JSON. The notebooks currently use the Groq Python SDK with `openai/gpt-oss-120b`; the request structure demonstrates chat-completion concepts as part of an Anthropic-style architecture preparation exercise.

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
6. Optionally control the assistant with a system prompt, adjust temperature, stream response chunks, or request structured JSON.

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

## 004 - System Prompts

**Notebook:** [004_System prompts.ipynb](./004_System%20prompts.ipynb)

### Purpose

This notebook shows how a system prompt can guide an assistant's behavior across a conversation. Its example uses an interactive math-tutor chatbot that is instructed to help solve problems step by step.

### Major Code

#### 1. Add an optional system prompt to the chat helper

The `chat()` helper accepts a `system` argument and inserts it before the user and assistant messages:

```python
def chat(messages, system=None):
    request_messages = list(messages)
    if system:
        request_messages.insert(0, {"role": "system", "content": system})
```

#### 2. Set the assistant's behavior

The notebook defines the tutor instructions and passes them to `chat()` on each turn:

```python
system = """
You are a patient math tutor. Help to solve the problem in the shortest steps possible.
"""

answer = chat(messages, system=system)
```

The interactive loop stores both user and assistant messages so each request can include the conversation history.

### Important Concepts

- **System prompt:** Provides high-level instructions that guide the assistant's responses.
- **Per-request context:** The system message is added to each API request; the application still sends conversation history explicitly.
- **Interactive chat:** The loop continues until the user enters `exit` or `quit`.

---

## 005 - Temperature

**Notebook:** [005_Temperature.ipynb](./005_Temperature.ipynb)

### Purpose

This notebook demonstrates how the `temperature` parameter influences variation in generated responses. It uses the same business-idea prompt with low and higher temperature settings.

### Major Code

#### 1. Add temperature to the chat helper

The helper defaults to a low temperature and passes the selected value to the API:

```python
def chat(messages, system=None, temperature=0.0):
    chat_completion = client.chat.completions.create(
        messages=messages,
        max_tokens=1000,
        model="openai/gpt-oss-120b",
        temperature=temperature,
    )
```

#### 2. Compare two temperature settings

The notebook sends a similar prompt with `temperature=0.0` and `temperature=1.0` to compare the responses:

```python
answer = chat(messages, temperature=0.0)
print(answer)
```

### Important Concepts

- **Lower temperature:** Usually favors more predictable, less varied token choices.
- **Higher temperature:** Usually increases variation in generated responses.
- **Not a guarantee of repeatability:** Temperature affects sampling; it does not guarantee identical outputs across requests.

---

## 006 - Response Streaming

**Notebook:** [006_Response Streaming.ipynb](./006_Response%20Streaming.ipynb)

### Purpose

This notebook demonstrates streaming a response as it is generated rather than waiting for the complete response. It shows the raw stream events, printing text deltas, and collecting the deltas into a final string.

### Major Code

#### 1. Enable streaming

Set `stream=True` in the chat-completion request. The returned object is an iterator of chunks:

```python
stream = client.chat.completions.create(
    messages=messages,
    max_tokens=1000,
    model="openai/gpt-oss-120b",
    temperature=0.5,
    stream=True,
)
```

#### 2. Print text as it arrives

Each chunk may contain a text delta. Check that the content is not `None` before printing:

```python
for event in stream:
    if event.choices[0].delta.content is not None:
        print(event.choices[0].delta.content, end="")
```

#### 3. Collect the complete response

Append each non-empty text delta and join the parts after the stream finishes:

```python
response_parts = []

for chunk in stream:
    text = chunk.choices[0].delta.content
    if text:
        response_parts.append(text)

final_message = "".join(response_parts)
```

### Important Concepts

- **Streaming:** `stream=True` returns incremental chunks rather than one completed message.
- **Text deltas:** Generated text is available through `chunk.choices[0].delta.content`.
- **Final response:** Joining the text deltas produces a complete string suitable for display or storage.
- **Chunk content can be empty:** A chunk may contain metadata or no text, so check the delta before using it.

---

## 007 - Structured Data and Stop Sequence

**Notebook:** [007_Structured Data and Stop Sequence.ipynb](./007_Structured%20Data%20and%20Stop%20Sequence.ipynb)

### Purpose

This notebook demonstrates two ways to request JSON output: a strict JSON Schema for student records and JSON Object Mode for a more flexible employee-data example. The shared `chat()` helper also accepts optional stop sequences.

### Major Code

#### 1. Pass optional request parameters

The helper adds `stop` and `response_format` to the Groq request only when they are provided:

```python
request_params = {}
if stop_sequences:
    request_params["stop"] = stop_sequences
if response_format is not None:
    request_params["response_format"] = response_format

chat_completion = client.chat.completions.create(
    messages=request_messages,
    model="openai/gpt-oss-120b",
    **request_params,
)
```

#### 2. Request JSON that follows a schema

The student example supplies a strict JSON Schema describing the expected `students` array and its fields. The response is then parsed and formatted:

```python
text = chat(messages, response_format=response_format)
student_data = json.loads(text)
print(json.dumps(student_data, indent=2))
```

#### 3. Request a flexible JSON object

For the employee example, JSON Object Mode asks for valid JSON without defining every field in advance:

```python
text = chat(
    messages,
    response_format={"type": "json_object"},
)
employee_data = json.loads(text)
```

The prompt describes the desired employee fields. JSON Object Mode ensures valid JSON syntax, while a strict schema is appropriate when the application requires specific fields and types.

### Important Concepts

- **JSON Schema:** Defines the expected object shape and field types; strict mode enforces the declared schema for supported models.
- **JSON Object Mode:** Requests a valid JSON object without enforcing a particular schema.
- **Stop sequences:** The helper maps `stop_sequences` to Groq's `stop` parameter. A stop sequence ends generation when encountered, so avoid a sequence that may appear at the beginning of the desired output.
- **Parsing:** `json.loads()` converts the response string into Python data; `json.dumps(..., indent=2)` makes it readable when printed.

---

## Learning Path

Study and run the notebooks in order:

1. **001:** Learn how to create a client and make one chat-completion request.
2. **002:** Learn how to retain two turns using a shared message list.
3. **003:** Learn how to turn the message pattern into a continuous interactive chatbot.
4. **004:** Learn how system prompts guide an assistant through a conversation.
5. **005:** Compare how low and higher temperature settings affect response variation.
6. **006:** Stream response chunks and collect them into a complete message.
7. **007:** Request structured JSON with a schema or JSON Object Mode, and learn how stop sequences work.

The main distinction between the notebooks is scope:

| Notebook | One request | Conversation history | Interactive loop |
|---|---:|---:|---:|
| 001 - Making a Request | Yes | No | No |
| 002 - Multi-Turn Conversation | One request per turn | Yes | Two-turn example |
| 003 - Chat Exercise | One request per turn | Yes | Continuous |
| 004 - System Prompts | One request per turn | Yes | Continuous |
| 005 - Temperature | Yes | No | No |
| 006 - Response Streaming | Yes, streamed | No | No |
| 007 - Structured Data and Stop Sequence | Yes | No | No |