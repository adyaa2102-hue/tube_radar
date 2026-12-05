# TubeRadar

Finding something to watch should not take longer than watching it. That is the idea of TubeRadar.

TubeRadar is a Python application that uses the Groq API to help users decide what to watch. I created this project to learn about API integration and to see how AI could make the task of picking a show easier.

## Features

- Uses the Groq API for AI-powered help.
- Loads API keys securely through environment variables.
- Uses `python-dotenv` to manage environment variables.
- Built with Python and Tkinter.

## Requirements

Before you begin you need:

- Python 3.9 or newer.
- A Groq API key.
- The packages listed in `requirements.txt`.

## Installation

First clone the repository:

```bash
git clone https://github.com/adyaa2102-hue/tube_radar
```

Move into the project directory:

```bash
cd tube_radar
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Setting Up the API Key

Create a file called `.env` in the project directory.

Add your Groq API key to it:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your API key and you are ready.

## Running the Application

Once everything is ready run:

```bash
python main.py
```

## API Key Security

A reminder about API keys:

- Do not upload your real `.env` file to GitHub.
- Do not share your API key in places.
- The repository contains a `.env.example` file that shows how to set the environment variables.
- Anyone who runs the project should use their Groq API key.

## Project Structure

Here is how the project files are arranged:

```text
tube_radar/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Dependencies

All required packages are listed in `requirements.txt`.

To install them run:

```bash
python -m pip install -r requirements.txt
```

## AI Usage

I used AI mainly for guidance and troubleshooting during development. Since this was my first time working with API integration, I initially wrote an experimental version while learning how to work with the Groq API, followed by a more polished version.

I also used AI to help me figure out how to get the demo link and to provide step-by-step terminal commands when I got stuck.

Some commits show 0 minutes tracked because I was moving things around, replacing the initial experimental code with the polished version, and organizing the repository while preparing the final project. These changes happened outside my tracked coding sessions.




