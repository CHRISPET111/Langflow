from langflow.custom import Component
from langflow.io import MessageTextInput, Output
from langflow.schema.message import Message
from langflow.inputs.inputs import HandleInput


class DynamicValueExtractor(Component):
    display_name = "Specific Value Displayer"
    description = (
        "Extracts nested values from incoming data based on up to 5 hierarchical keys."
    )
    icon = "search"
    name = "SpecificValueDisplayer"

    # ---------- Inputs ----------
    inputs = [
        HandleInput(
            name="input_value",
            display_name="Inputs",
            info="Message or dictionary input to extract data from.",
            input_types=["Data", "DataFrame", "Message"],
            required=True,
        ),
        MessageTextInput(name="key_level_1", display_name="Level 1", info="Key of the first level.", value=""),
        MessageTextInput(name="key_level_2", display_name="Level 2", info="Key of the second level.", value=""),
        MessageTextInput(name="key_level_3", display_name="Level 3", info="Key of the third level.", value=""),
        MessageTextInput(name="key_level_4", display_name="Level 4", info="Key of the fourth level.", value=""),
        MessageTextInput(name="key_level_5", display_name="Level 5", info="Key of the fifth level.", value=""),
    ]

    # ---------- Outputs ----------
    outputs = [
        Output(display_name="Message Output", name="message_output", method="extracted_value"),
    ]

    # ---------- Main Build ----------
    def build(
        self,
        input_value: dict = None,
        key_level_1: str = None,
        key_level_2: str = None,
        key_level_3: str = None,
        key_level_4: str = None,
        key_level_5: str = None,
        **kwargs,
    ) -> Message:
        """Executes the component logic."""
        return self.extracted_value(
            input_value, key_level_1, key_level_2, key_level_3, key_level_4, key_level_5
        )

    # ---------- Extraction Logic ----------
    def extracted_value(
        self,
        input_value: dict,
        key_level_1: str,
        key_level_2: str,
        key_level_3: str,
        key_level_4: str,
        key_level_5: str,
        **kwargs,
    ) -> Message:
        key_inputs = [k for k in [key_level_1, key_level_2, key_level_3, key_level_4, key_level_5] if k]

        try:
            # Handle Message or plain dict
            data = input_value.content if isinstance(input_value, Message) else input_value

            # Traverse nested dictionary by key sequence
            for key in key_inputs:
                if isinstance(data, dict) and key in data:
                    data = data[key]
                else:
                    return Message(content=f"❌ Key not found: '{key}'")

            # Success
            return Message(content=data)

        except Exception as e:
            return Message(content=f"⚠️ Error during extraction: {str(e)}")


# ---------- Utility: print all paths ----------
def print_json_paths(data, prefix=""):
    """Recursively prints all possible JSON key paths."""
    if isinstance(data, dict):
        for k, v in data.items():
            path = f"{prefix}→{k}" if prefix else k
            print(path)
            print_json_paths(v, path)
    elif isinstance(data, list):
        for i, item in enumerate(data):
            print_json_paths(item, f"{prefix}[{i}]")


# ---------- Test Section ----------
if __name__ == "__main__":
    import json
    from pathlib import Path

    JSON_PATH = Path(r"C:\Users\chris\OneDrive\Desktop\New folder\Json-Format.json")

    def load_json_file() -> dict:
        """Load JSON safely or create fallback file if missing or invalid."""
        if not JSON_PATH.exists() or JSON_PATH.stat().st_size == 0:
            print("⚠️ JSON file missing or empty — creating fallback sample.")
            data = {
                "Data": {
                    "Meta": {
                        "command": "Start",
                        "phase": "Active",
                        "state": "Running",
                        "mode": "Demo"
                    }
                }
            }
            with open(JSON_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print(f"✅ Created fallback at: {JSON_PATH}")
            return data

        try:
            with open(JSON_PATH, "r", encoding="utf-8") as file:
                data = json.load(file)
            return data
        except json.JSONDecodeError:
            print("⚠️ Invalid JSON detected — recreating fallback.")
            data = {
                "Data": {
                    "Meta": {
                        "command": "Start",
                        "phase": "Active",
                        "state": "Running",
                        "mode": "Demo"
                    }
                }
            }
            with open(JSON_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            return data

    # ---------- Load and Inspect ----------
    message_object = load_json_file()

    print("\n🗂️  JSON Structure (All Key Paths):")
    print_json_paths(message_object)
    print("-----------------------------")

    # ---------- Run Extraction ----------
    component = DynamicValueExtractor()

    result = component.build(
        input_value=message_object,
        key_level_1="Data",
        key_level_2="Meta",
        key_level_3="phase"
    )

    print("\n-----------------------------")
    print(f"✅ Extracted Value: {result.content}")
    print("-----------------------------")
