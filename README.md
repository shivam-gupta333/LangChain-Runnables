# LangChain Runnables Exploration

This repository contains a collection of Python scripts demonstrating various LangChain Expression Language (LCEL) components, specifically focusing on **Runnables**. These examples show how to compose chains, handle parallel execution, use lambdas, and implement conditional branching.

---

## 🛠 Prerequisites

Before running the scripts, ensure you have the following set up:

1.  **Environment Variables**: Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=your_api_key_here
    ```
2.  **Dependencies**: Install the required packages using pip:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🚀 Runnable Examples

### 1. [Sequence Runnable](file:///c:/Users/ASUS/Desktop/Langchain-Runnables/sequence_runnable.py)
Demonstrates the basic `RunnableSequence` (or the `|` operator). It chains a prompt to an LLM, then to another prompt, and finally to an output parser.
- **Workflow**: Topic → Joke Generator → Explanation Generator → String Output.

### 2. [Parallel Runnable](file:///c:/Users/ASUS/Desktop/Langchain-Runnables/parallel_runnable.py)
Shows how `RunnableParallel` can execute multiple chains simultaneously on the same input.
- **Workflow**: Topic → (Tweet Generator & Instagram Post Generator) → Combined Dict Output.

### 3. [Passthrough Runnable](file:///c:/Users/ASUS/Desktop/Langchain-Runnables/passthrough_runnable.py)
Uses `RunnablePassthrough` to pass the original input (or the output of a previous step) through to the next step, often used within `RunnableParallel` to keep data available for later stages.
- **Workflow**: Topic → Joke Generator → (Original Joke & Explanation) → Final Result.

### 4. [Lambda Runnable](file:///c:/Users/ASUS/Desktop/Langchain-Runnables/lambda_runnable.py)
Integrates custom Python functions into the chain using `RunnableLambda`. This allows for arbitrary logic (like word counting) to be part of the flow.
- **Workflow**: Topic → Tweet Generator → (Tweet & Word Count) → Result.

### 5. [Branch Runnable](file:///c:/Users/ASUS/Desktop/Langchain-Runnables/branch_runnable.py)
Implements conditional logic with `RunnableBranch`. It routes the execution flow based on a condition (e.g., the length of a generated report).
- **Workflow**: Topic → Report Generator → If length > 200 words? Summarize : Pass through.

---

## 📝 Project Structure

- `main.py`: Entry point for the project.
- `requirements.txt`: List of dependencies.
- `.gitignore`: Files and directories to be ignored by Git.
- `.env`: (Local only) Environment variables.

---

## 📖 How to Run

To run any of the examples, simply execute the corresponding Python script:

```bash
python branch_runnable.py
```
*(Replace `branch_runnable.py` with the filename of the example you want to run.)*
