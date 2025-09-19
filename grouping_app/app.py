from flask import Flask, render_template, request
from nlp_processor import get_grouping_config, generate_xml

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    xml_output = ""
    error_message = ""
    if request.method == 'POST':
        user_text = request.form['user_text']
        if user_text:
            try:
                # 1. Get structured config from NLP module
                config = get_grouping_config(user_text)
                
                # 2. Generate XML from the config
                if "error" in config:
                    error_message = config["error"]
                else:
                    xml_output = generate_xml(config)
            
            except Exception as e:
                error_message = f"An unexpected error occurred: {e}. Have you trained the Rasa model and updated the model path in nlp_processor.py?"

    return render_template('index.html', xml_output=xml_output, error=error_message)

if __name__ == '__main__':
    print("Flask app starting on http://127.0.0.1:5000")
    print("NOTE: Ensure your Rasa model is trained and the path is correct in nlp_processor.py")
    app.run(debug=True)