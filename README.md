# Story Essence Engine

A desktop application designed to help you collect, manage, and leverage your brand's core stories to generate new, original content for various social media platforms.

## Features

- **Graphical User Interface**: A user-friendly interface built with Python's Tkinter library.
- **AI-Powered Generation**: Uses Google's Gemini API to create new content based on your brand's essence.
- **Story Management**: Easily add and store your brand's origin stories, founder anecdotes, mission statements, and more.
- **Categorized Inputs**:
    - Add unstructured stories using a simple free-text field.
    - Use guided templates for specific story types, like a "Founder Story" survey.
- **Multi-Platform Output**: Generate content tailored for Twitter, LinkedIn, Facebook, and more.

## Requirements

- Python 3.6+
- pip (Python package installer)

## Setup and Installation

Follow these steps to get the Story Essence Engine running on your local machine.

### 1. Set Up a Virtual Environment

It is highly recommended to use a virtual environment to keep the project's dependencies isolated.

- **Navigate to the project directory in your terminal:**
  ```bash
  cd path/to/story-essence-engine
  ```

- **Create the virtual environment:**
  ```bash
  python -m venv venv
  ```

- **Activate the virtual environment:**
  - **On Windows (Command Prompt):**
    ```bash
    venv\Scripts\activate
    ```
  - **On macOS and Linux:**
    ```bash
    source venv/bin/activate
    ```
  Your terminal prompt should now be prefixed with `(venv)`.

### 2. Install Dependencies

Install all the required Python libraries using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 3. Set Your Google API Key

The application uses the Google Gemini API, which requires an API key.

- **Get your key**: Visit the [Google AI for Developers](https://ai.google.dev/) website to create your API key.

- **Set the key as an environment variable**: Before running the app, you must set the `GOOGLE_API_KEY` in your current terminal session.
  - **On Windows (Command Prompt):**
    ```bash
    set GOOGLE_API_KEY=your_api_key_here
    ```
  - **On macOS and Linux:**
    ```bash
    export GOOGLE_API_KEY='your_api_key_here'
    ```
  **Important**: Replace `your_api_key_here` with your actual key. This is a secret key and should not be shared. You will need to set this variable every time you open a new terminal session.

## How to Use

### 1. Run the Application

With your virtual environment active and the API key set, run the following command from the project root directory:

```bash
python gui.py
```

The application window should appear.

### 2. Adding a Story

- Go to the **"Add Story"** tab.
- Select a category from the dropdown menu ("Free Text Story" or "Founder Story (Survey)").
- The input area will change based on your selection.
- Fill in the details and click **"Save Story"**.

### 3. Generating a Story

- Go to the **"Generate Story"** tab.
- Enter a prompt describing the content you want to create (e.g., "a tweet announcing our new partnership").
- Select the target platform from the dropdown menu.
- Click **"Generate Story"** and wait for the AI to produce the content in the text box below.
