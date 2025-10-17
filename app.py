import json
import os
from flask import Flask, jsonify, Response
from datetime import datetime, timezone
import requests
import logging as logger
from dotenv import load_dotenv
from flasgger import Swagger
from flask_cors import CORS


load_dotenv()
logger.basicConfig(
    level=logger.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
)
app = Flask(__name__)
CORS(app)
swagger = Swagger(app)

def handle_error(error):
    """
    error handler for response

    parameters:
    -error string
    """
    err = {
        'status': 'fail',
        'error': error,
        'timestamp': datetime.now(timezone.utc).isoformat()
        }
    return err

@app.route("/me", methods=["GET"])
def Profile():
    """
    A simple profile endpoint
    ---
    responses:
        200:
            description: returns my info, time, and cat fact.
            examples:
                {"status": "success", "user": {"email": "johndoe@gmail.com", "name": "John Doe", "stack": "Python/Flask"}, "timestamp": "2025-10-17T12:28:15.674906+00:00", "fact": "A cat's hearing is much more sensitive than humans and dogs."}
    """
    name = os.getenv("NAME")
    email = os.getenv("EMAIL")
    fact_url = os.getenv("FACT_URL")
    
    user = {
        'email': email,
        'name': name,
        'stack': 'Python/Flask'
    }
    timestamp = datetime.now(timezone.utc).isoformat()
    try:
        response = requests.get(fact_url, timeout=10)
        response.raise_for_status()
        fact = response.json()['fact']
    except requests.exceptions.Timeout:
        logger.error("Request timed out")
        return jsonify(
            handle_error("The request to the external API timed out.")), 502
    except requests.exceptions.ConnectionError:
        logger.error("Failed to connect to external API")
        return jsonify(handle_error('Failed to connnect to external ApI')), 502
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error: {e}")
        return jsonify(handle_error('HTTp_errir')), 500
    except ValueError:
        logger.error("Invalid JSON from external API")
        return jsonify(handle_error( "The external API did not return valid JSON.")), 500

    except requests.exceptions.RequestException as e:
        logger.error(f"General request error: {e}")
        return jsonify(hamdle_error("An unexpected error occurred: {str(e)}")), 500

    api_response = {
        'status': 'success',
        'user': user,
        'timestamp': timestamp,
        'fact' : fact
        }
    api_json = json.dumps(api_response, sort_keys=False)
    return Response(api_json, mimetype='application/json'), 200

if __name__ == "__main__":
    app.run(debug=False)
