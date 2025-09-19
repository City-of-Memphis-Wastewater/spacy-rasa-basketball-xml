import spacy
from rasa.nlu.model import Interpreter
import asyncio
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Load the spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading 'en_core_web_sm' model...")
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# Load the trained Rasa NLU model
# IMPORTANT: Make sure you have trained a Rasa model first by running `rasa train nlu --nlu-data rasa_config/nlu.yml --config rasa_config/config.yml --out models`
try:
    interpreter = Interpreter.load("models/nlu-20250919-154335-rapid-caper.tar.gz") # NOTE: Replace with your actual model file name!
except Exception as e:
    print(f"Error loading Rasa model: {e}")
    print("Please ensure you have trained a model and updated the filename in nlp_processor.py")
    interpreter = None

def extract_data_points(text: str) -> list:
    """Uses spaCy to find potential data points (nouns and noun chunks)."""
    doc = nlp(text)
    # A simple approach: look for nouns that aren't part of the grouping entities
    # A more complex system would analyze dependencies.
    data_points = [chunk.text for chunk in doc.noun_chunks]
    
    # A simple filter to remove common non-data words
    stop_words = {'i', 'data', 'stats', 'statistics'}
    return [dp for dp in data_points if dp.lower() not in stop_words]


def get_grouping_config(user_text: str) -> dict:
    """
    Processes user text with Rasa and spaCy to get the full configuration.
    """
    if not interpreter:
        raise Exception("Rasa interpreter is not loaded.")

    # Use an event loop for Rasa's async prediction function
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    result = loop.run_until_complete(interpreter.parse(user_text))
    loop.close()

    intent = result.get("intent", {}).get("name")
    if intent != "group_data":
        return {"error": "Could not determine the intent to group data. Please be more specific."}

    # Extract entities from Rasa
    entities = {entity["entity"]: entity["value"] for entity in result.get("entities", [])}
    
    # Extract data points using spaCy
    data_points = extract_data_points(user_text)

    # Filter out grouping entities from data points to avoid duplication
    grouping_values = entities.values()
    final_data_points = [dp for dp in data_points if dp not in grouping_values]
    
    config = {
        "group": entities.get("group_level_1", "group_1"),
        "subgroup": entities.get("group_level_2", "subgroup_1"),
        "entity": entities.get("entity_level", "entity"),
        "data_points": final_data_points
    }
    return config

def generate_xml(config: dict) -> str:
    """Generates the XML configuration file from a dictionary."""
    if "error" in config:
        return config["error"]

    root = ET.Element("GroupingConfiguration")
    
    # Group Level
    group_el = ET.SubElement(root, "Group", name=config['group'].title(), id=config['group'].lower())
    
    # SubGroup Level
    subgroup_el = ET.SubElement(group_el, "SubGroup", name=config['subgroup'].title(), id=config['subgroup'].lower())
    
    # Entity Level
    entity_el = ET.SubElement(subgroup_el, "Entity", name=config['entity'].title(), id=config['entity'].lower())
    
    # Data Points
    data_points_el = ET.SubElement(entity_el, "DataPoints")
    if config.get("data_points"):
        for point in config["data_points"]:
            ET.SubElement(data_points_el, "Point", name=point.title(), type="numeric") # Default type
    else:
        ET.SubElement(data_points_el, "Point", name="Value", type="any")


    # Pretty print the XML
    xml_str = ET.tostring(root, 'utf-8')
    parsed_str = minidom.parseString(xml_str)
    return parsed_str.toprettyxml(indent="  ")