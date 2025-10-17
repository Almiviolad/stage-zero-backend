# Project Title

HnG stage_zero task: Profile API

## Summary

sends profile info and a random cat fact

## Requirements

- Python 3.8+ (adjust to the version used)
- Virtualenv or venv
- Flask
- flasgger (Swagger)
- dotenv
- requests

## Installation

1. Clone the repo
   ```
   git clone git@github.com:Almiviolad/stage-zero-backend.git
   cd stage_zero_backend
   ```
2. Create and activate virtual environment
   ```
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```
3. Install dependencies
   ```
   pip install -r requirements.txt
   ```

## Running the app

- If app.py exposes a Flask app, common commands:
  ```
  python app.py
  # or
  export FLASK_APP=app.py
  export FLASK_ENV=development
  flask run --host=0.0.0.0 --port=5000
  ```
- Note any differences (e.g. `if __name__ == "__main__": app.run()` in app.py)

## API / Endpoints

- GET /me — get json data of profile and random cat fact
