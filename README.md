### `README.md`

# Grouping App — XML Configuration Generator

This is a mock-up web application that combines **Flask**, **Rasa**, and **spaCy** to transform free-form text descriptions into a structured **XML grouping configuration file**.

---

## 🚀 Features

- **Flask Web Interface:** A simple front end for entering grouping instructions.
- **Rasa NLU:** Extracts user **intent** (e.g., `group_data`) and **entities** (group levels, entity levels) from text.
- **spaCy Analysis:** Finds additional **data points** or metrics mentioned in the text.
- **Dynamic XML Generation:** Combines extracted information into a ready-to-use XML configuration file.

---

## 🗂 Project Structure

```

/grouping\_app
|
\|-- /rasa\_config
\|   |-- config.yml       # Rasa pipeline configuration
\|   |-- nlu.yml          # Rasa training examples
|
\|-- /templates
\|   |-- index.html       # Frontend form and output
|
\|-- app.py               # Flask application entry point
\|-- nlp\_processor.py     # Rasa + spaCy integration logic
\|-- requirements.txt     # Python dependencies

````

---

## ⚙️ How It Works

1. **User Input:** You describe your data and desired grouping in a web form.
2. **Rasa NLU:** Identifies your **intent** and **entities** (group levels, entity level).
3. **spaCy:** Finds specific data points (like metrics or attributes).
4. **XML Generation:** Creates a structured XML file.
5. **Output:** Displays the XML configuration in the browser.

---

## 📦 Installation & Setup

### 1. Clone or Create the Project

Make sure your folder matches the structure above.

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/Mac
# or
.venv\Scripts\activate           # Windows PowerShell
````

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the spaCy English Model

```bash
python -m spacy download en_core_web_sm
```

### 5. Train the Rasa NLU Model

```bash
rasa train nlu \
  --nlu-data rasa_config/nlu.yml \
  --config rasa_config/config.yml \
  --out models
```

Rasa will produce a `.tar.gz` model file inside `models/`.
Copy that filename and update the `Interpreter.load(...)` path in `nlp_processor.py`.

---

## ▶️ Running the App

```bash
python app.py
```

Then open your browser to:

```
http://127.0.0.1:5000
```

Enter a sentence like:

```
Group my players by team and then by position. They have stats for points and assists.
```

You’ll see the generated XML configuration below the form.

---

## 📝 Example Workflow

1. **Input:**
   `Group my players by team and then by position. They have stats for points and assists.`

2. **Output XML (simplified):**

```xml
<GroupingConfiguration>
  <Group name="Team" id="team">
    <SubGroup name="Position" id="position">
      <Entity name="Players" id="players">
        <DataPoints>
          <Point name="Points" type="numeric"/>
          <Point name="Assists" type="numeric"/>
        </DataPoints>
      </Entity>
    </SubGroup>
  </Group>
</GroupingConfiguration>
```

---

## 🛠 Troubleshooting

* **Rasa Model Not Found:** Make sure you’ve trained the model and updated the filename in `nlp_processor.py`.
* **spaCy Model Missing:** Run `python -m spacy download en_core_web_sm`.
* **Python Version:** Rasa 3.6.x only supports Python `<3.11`. Use Python 3.10.x for best compatibility.

---

## 📄 License

BSD 3-Clause License © 2025 George Clayton Bennett

### Third-Party Licenses

This project uses the following third-party libraries:

- **Rasa** (Apache License 2.0) – see [thirdparty/rasa_LICENSE.txt](./thirdparty/rasa_LICENSE.txt)
- **Flask** (BSD-3)
- **spaCy** (MIT)


