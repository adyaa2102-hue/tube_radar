# Tube Radar
    Tube Radar is an app made using python and tkinter that recommends users what channels to watch based on their preferred theme.
# Screenshot
    <img width="800" alt="TubeRadar" src="https://github.com/user-attachments/assets/3cd417a3-4e60-463a-9806-9d7456ddb399" />
# Features
    - Made using Python 3.14 model
    - Made using tkinter
    - Uses Groq API key
    - Loads environment variables using python dot.env
    - Gives recommendation in bullet points with a brief overview of what each channel provides
## How to run the application
    1. Go to the Releases section on the right side of this repository.
    2. Download the latest TubeRadar-macOS.zip file and unzip it.
    3. Double-click TubeRadar.app to start the app.
# How it works
    1. The interface built using Tkinters standard library takes the input topic and sends a request over HTTPS using urllib and ssl modules.
    2. A FastAPI server deployed on Render receives the topic attaches a Groq API key in environment variables to generate response.

# What I learned
    Tube Radar is my first time working with API keys while still learning how to build Graphical User Interfaces through python. The project involved watching endless tutorials to figure out the silliest bug in my code and learning how to generate readable answers for users though I have always visioned AI models to be prfect at everything. During Tube Radar i struggled to display basic boxes and recieve data entry from user.Connecting the information provided with the prompt given to AI model involved learning and problem solving in its own sort. Neverthless,Tube Radar is a memorable project for me.
# Credits
    [helped learn tkinter from basics](https://youtu.be/6aKmTV6eYt8?si=0NVve8B8Qev2XYWG)
    [helped learn how to fetch Groq api key](https://youtu.be/TTG7Uo8lS1M?si=STC-hP_TK1Cyjzrf)
# AI usage
    I have used AI in this project for guidance as I created an experimental version of my code before writing a more polished and displayable version. AI has guided me during downloading of the API key and helped me learn more about infrasturcture of Groq API key.
    AI was previously used in writing the README however I assure all readers that this version 100% human written
    AI has been used for framing sentences and prompt in get_demo_recommendations function for displaying predefined recommendations for selected topic.




