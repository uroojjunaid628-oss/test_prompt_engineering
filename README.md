# LLM Prompt Testing Chatbot

## Overview

The **LLM Prompt Testing Chatbot** is a command-line application built using **Python**, **LangChain**, and the **Groq API**. The project is designed to test different prompt engineering scenarios by using predefined prompt templates and sample input data.

Instead of manually entering prompts each time, the application automatically loads the selected prompt and its corresponding scenario data, sends it to the Groq LLM, and displays the generated response. This modular structure makes the project organized, reusable, and easy to extend.

---

## Features

- Interactive command-line interface
- 10 prompt engineering scenarios
- Automatic prompt selection
- Predefined scenario test data
- Integration with Groq Llama 3.1 using LangChain
- Modular and scalable project structure
- Easy to add new prompts and scenarios

---

## Technologies Used

- Python
- LangChain
- Groq API
- Llama 3.1 8B Instant
- Python Dotenv

---

## Project Structure

```
prompts-project/
│
├── main.py              # Main application
├── prompts.py           # Prompt templates
├── scenario_data.py     # Sample test data
├── .env                 # API key
├── requirements.txt     # Project dependencies
└── README.md
```

---

## Prompt Scenarios

The project currently supports the following prompt engineering tasks:

1. News Summarization
2. Meeting Notes Summarization
3. Email Writing
4. Professional Email Reply
5. English to Urdu Translation
6. Grammar Correction
7. Sentiment Analysis
8. Information Extraction
9. Python Code Generation
10. Code Explanation & Debugging

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project folder

```bash
cd prompts-project
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Project

Run the following command:

```bash
python main.py
```

The application will display a list of available prompt scenarios. Select a scenario number, and the chatbot will automatically load the corresponding prompt template and sample input before generating a response.

---

## How It Works

1. The application loads the available prompt templates from `prompts.py`.
2. It loads the predefined test data from `scenario_data.py`.
3. The user selects a prompt scenario from the menu.
4. The selected prompt is combined with its matching test data.
5. The completed prompt is sent to the Groq LLM.
6. The generated response is displayed in the terminal.

---

## Future Improvements

- Add more prompt engineering scenarios
- Support custom user input
- Store prompts in JSON or YAML files
- Export generated responses
- Add a graphical user interface (GUI)

---

## Learning Outcomes

This project helped in understanding:

- Prompt Engineering
- Prompt Template Design
- LangChain Integration
- Groq API Integration
- Large Language Model (LLM) Interaction
- Modular Python Project Structure
- Environment Variable Management

---

## Author

Developed as part of a Prompt Engineering learning project using **Python**, **LangChain**, and the **Groq API** to explore different prompt engineering techniques and evaluate LLM responses.