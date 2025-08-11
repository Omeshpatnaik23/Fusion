# Fusion AI Assistant

A voice-activated personal assistant that responds to "Hey Fusion" and answers your questions.

## Features

- Voice activation with the wake phrase "Hey Fusion"
- Provides time and date information
- Searches Wikipedia
- Opens web searches in your browser
- Tells jokes and random facts
- Takes and reads back notes
- Sets reminders
- Gets news headlines (requires API key)
- Opens applications (Notepad, Calculator, Paint, Word, Excel)
- Changes voice settings
- Personalized greetings
- Basic conversation capabilities
- Screen capture and OCR (reads text from your screen)
- Smart home device control simulation
- Language translation
- Currency conversion
- Mood-based music recommendations
- YouTube music playback
- Daily health tips and motivational quotes

## Setup Instructions

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

2. For OCR functionality, install Tesseract OCR:
   - Windows: Download and install from https://github.com/UB-Mannheim/tesseract/wiki
   - Mac: `brew install tesseract`
   - Linux: `sudo apt install tesseract-ocr`

3. Run the assistant:
   ```
   python fusion_assistant.py
   ```

4. Activate by saying "Hey Fusion" and then ask your question

## Usage Examples

- "Hey Fusion" (to wake up the assistant)
- "What time is it?"
- "What's today's date?"
- "Tell me a joke"
- "Tell me an interesting fact"
- "Search for pizza recipes"
- "Wikipedia artificial intelligence"
- "Take a note: Remember to buy groceries"
- "Read my notes"
- "Remind me to check email in 10 minutes"
- "Open notepad"
- "Open calculator"
- "Change voice"
- "Call me John"
- "What's in the news today?"
- "Take a screenshot"
- "Read my screen"
- "Translate hello to Spanish"
- "Convert 100 USD to EUR"
- "Recommend music for a happy mood"
- "Play Despacito" (opens YouTube)
- "Give me a health tip"
- "Motivate me"
- "Turn on the lights" (simulation)
- "Set thermostat to 72" (simulation)

## Exiting the Assistant

- Say "exit", "quit", "bye", or "goodbye" to exit the program
- Say "stop listening", "that's all", or "go to sleep" to make Fusion stop listening until you say "Hey Fusion" again