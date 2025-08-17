# Sentiment Analysis and Automated Response Generation
This project provides a simple yet powerful solution for analyzing customer reviews and automatically generating context-aware responses. It combines data analysis and visualization capabilities with an AI-powered text generation model.

The project is split into two main agents:

Data Analysis Agent: This script processes review data, calculates daily sentiment counts, and generates a visual bar chart to show trends over time.

Automated Response Agent: This agent uses the Gemini AI model to read a customer review and generate a polite, professional, and context-aware response based on the sentiment of the review.

Prerequisites
Before you can run this project, you need to set up your environment and install the necessary dependencies.

Python 3.8+

A Google API Key for accessing the Gemini model.

Installation
Clone the repository or download the project files.

Create a virtual environment to manage the project dependencies. This is a best practice to avoid conflicts with other Python projects.

# Using venv (recommended)
```bash
python -m venv venv
```

# Activate the virtual environment
# On Windows:
```bash
.\venv\Scripts\activate
```
# On macOS/Linux:
```bash
source venv/bin/activate
```

Install the required libraries using pip.

```bash
pip install -r requirements.txt
```

Set up your Google API Key.

Create a file named .env in the root directory of the project.

Add your Google API Key to this file in the following format:

```bash
GOOGLE_API_KEY="your_api_key_here"
```

Usage
The project is designed to be modular. You can run each agent separately or integrate them into a larger application.

1. Running the Data Analysis Agent
This script will read a CSV file, analyze the data, and save a plot to your local directory.

Make sure you have a CSV file named restaurant_reviews.csv inside a data folder. A sample CSV is provided in the project.

The script expects columns named timestamp and sentiment.

# To run the script, simply execute the file:
# This will generate and save plots.
```bash
python sentiment_plotting_agent_file.py
```

The plots will be saved as sentiment_plot_YYYY-MM-DD_to_YYYY-MM-DD.png.

2. Running the Automated Response Agent
This script will use the Gemini model to generate responses to sample reviews.

# Simply execute the file to see example responses printed to the console:
```bash
python feedback_response_agent_file.py
```

You can modify the review_text variables in the if __name__ == "__main__": block to test the agent with your own reviews.

Customization
Change the AI Model: You can easily swap the gemini-2.0-flash model for another Gemini model (e.g., gemini-1.5-pro) by changing the model parameter in the ChatGoogleGenerativeAI initialization.

Modify the Prompt: The prompt_template is designed to be easily customized. You can adjust the tone, persona, or instructions given to the AI to fit your specific needs.

Integrate with a Web App: The two agents can be easily wrapped in a Flask or FastAPI application to create a web-based dashboard for live sentiment monitoring and response management.

Contributing
Contributions are welcome! If you find a bug or have an idea for an improvement, feel free to open an issue or submit a pull request.

Name: Sandiru Samrakoon
University: University of Kelaniya
Year: 4th year