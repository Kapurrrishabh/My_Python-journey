# My Python Journey

Small programs I wrote while learning Python, from the first `hello world` to a face-recognition attendance system.

## Projects

| Program | What it does | Needs |
|---|---|---|
| [Face recognition attendance](face%20recognition/main.py) | Recognises known faces on the webcam and writes names and times to a CSV file named after the date | `face_recognition`, `opencv-python`, `numpy` |
| [GeeksforGeeks progress reporter](automated%20whatsapp%20msging%20and%20web%20scraping/gfg_decoder.py) | Reads the number of solved problems from a GeeksforGeeks profile and sends a daily WhatsApp report at 23:55 | `requests`, `beautifulsoup4`, `pywhatkit`, `schedule` |
| [Weather app](starter/weather%20app/main.py) | A Tkinter window with temperature, conditions and icon | `requests`, `pillow` |
| [Alarm clock](starter/alarm%20clock/alarm.py) | Plays a sound at a time you enter | `pygame` |
| [RoboSpeaker](starter/robo%20speaker/main.py) | Speaks what you type. macOS only, because it uses `say` | none |
| [Hangman](starter/hangman.py) | Word guessing in the terminal | none |
| [Number guessing game](starter/number_guessing_game.py) | Find a number from 1 to 100 with higher and lower hints | none |
| [Countdown timer](starter/timer.py) | Counts down from a number of seconds | none |

## Run them

```bash
git clone https://github.com/Kapurrrishabh/My_Python-journey.git
cd My_Python-journey
python3 -m venv .venv && source .venv/bin/activate
pip install requests pillow pygame
python "starter/hangman.py"
```

Run everything from the repository folder, because some programs use paths relative to it. Install only what a program needs, as listed in the table. `face_recognition` builds `dlib`, which needs CMake and a C++ compiler.

## Set up before running

- **Face recognition:** put one clear photo per person in `face recognition/known faces/`, then change the file names and names at the top of `main.py`. Press `q` to stop.
- **Progress reporter:** set your own `USERNAME` and `WHATSAPP_NUMBER`. WhatsApp Web must be signed in. The script finds the score by a CSS class on the page, so it breaks when GeeksforGeeks changes its site.
- **Weather app:** get a free key from [weatherapi.com](https://www.weatherapi.com) and put it in the URL in `get_weather`. The city in that URL is fixed to Indore, so the search box has no effect until you replace it with `{city}`.
