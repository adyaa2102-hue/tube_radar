# Tube Radar
    Tube Radar is an app made using python and tkinter that recommends users what channels to watch based on their preferred theme.
# Screenshot
    <img width="800" alt="TubeRadar" src="https://github.com/user-attachments/assets/3cd417a3-4e60-463a-9806-9d7456ddb399" />
# Demo link
    [Try out Tube Radar here](https://github.com/adyaa2102-hue/tube_radar/releases)
# Features
    - Made using Python 3.14 model
    - Made using tkinter
    - Uses Groq API key
    - Loads environment variables using python dot.env
    - Gives recommendation in bullet points with a brief overview of what each channel provides
# Installation Guide
    1. Clone this repository:
        git clone https://github.com/adyaa2102-hue/tube_radar
    2. Install dependencies
        pip install groq python-dotenv
## How to run the application
    1. After your done with everything run:
        'python run main.py'
# How it works
    Tube Radar works using Groq API key to connect the app with external data and AI models. It allows the app find information about the channels and generate recommendation based on preferences without building a massive databade from scratch.
## Demo Mode
    In case no API_KEY is found, TubeRadar automatically launches in Demo Mode.Demo Mode checks if a valid API key is available during startup and switches to a pre written local response when it is missing. 
# What I learned
    Tube Radar is my first time working with API keys while still learning how to build Graphical User Interfaces through python. The project involved watching endless tutorials to figure out the silliest bug in my code and learning how to generate readable answers for users though I have always visioned AI models to be prfect at everything. During Tube Radar i struggled to display basic boxes and recieve data entry from user.Connecting the information provided with the prompt given to AI model involved learning and problem solving in its own sort. Neverthless,Tube Radar is a memorable project for me.
# Credits
    [helped learn tkinter from basics](https://youtu.be/6aKmTV6eYt8?si=0NVve8B8Qev2XYWG)
    [helped learn how to fetch Groq api key](https://youtu.be/TTG7Uo8lS1M?si=STC-hP_TK1Cyjzrf)
# AI usage
    I have used AI in this project for guidance as I created an experimental version of my code before writing a more polished and displayable version. AI has guided me during downloading of the API key and helped me learn more about infrasturcture of Groq API key.
    AI was previously used in writing the README however I assure all readers that this version 100% human written
    AI has been used for framing sentences and prompt in get_demo_recommendations function for displaying predefined recommendations for selected topic.




