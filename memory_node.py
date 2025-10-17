from langflow.custom import Component
from langflow.io import MessageTextInput, Output
from langflow.schema.message import Message
from langflow.inputs.inputs import HandleInput


class SimpleMemory(Component):
    display_name = "Simple Memory"
    description = "Stores and retrieves key-value pairs dynamically within a Langflow session."
    icon = "brain"
    name = "SimpleMemory"

    # Static memory shared across component instances
    MEMORY = {}

    # ---------- Input Definitions ----------
    inputs = [
        MessageTextInput(
            name="key",
            display_name="Memory Key",
            info="The name of the variable to store or retrieve.",
            value=""
        ),
        MessageTextInput(
            name="value",
            display_name="Memory Value",
            info="If provided, this value will be stored under the given key.",
            value=""
        ),
    ]

    # ---------- Output Definitions ----------
    outputs = [
        Output(display_name="Memory Output", name="memory_output", method="get_memory")
    ]

    # ---------- Core Build Logic ----------
    def build(self, key: str = "", value: str = "", **kwargs) -> Message:
        """
        Stores or retrieves values in the in-memory dictionary.
        If a value is provided, it stores it.
        If not, it retrieves the value associated with the key.
        """
        # 1️⃣ Store a value if provided
        if value:
            self.MEMORY[key] = value
            return Message(content=f"✅ Stored: {key} = {value}")

        # 2️⃣ Retrieve a stored value
        if key in self.MEMORY:
            return Message(content=f"🧠 Retrieved: {key} = {self.MEMORY[key]}")

        # 3️⃣ Handle missing key
        return Message(content=f"⚠️ No memory found for key: {key}")

    def get_memory(self, **kwargs) -> Message:
        """Return the entire memory dictionary."""
        return Message(content=self.MEMORY)


# ---------- Optional Utility for Persistent Memory ----------
# Uncomment this section if you want the memory to survive between runs
"""
import json, os

class PersistentMemory(SimpleMemory):
    FILE_PATH = "memory_store.json"

    def _load_memory(self):
        if os.path.exists(self.FILE_PATH):
            with open(self.FILE_PATH, "r", encoding="utf-8") as f:
                self.MEMORY = json.load(f)

    def _save_memory(self):
        with open(self.FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(self.MEMORY, f, indent=4, ensure_ascii=False)

    def build(self, key: str = "", value: str = "", **kwargs) -> Message:
        self._load_memory()
        result = super().build(key, value)
        self._save_memory()
        return result
"""


# ---------- Local Test Section (for VS Code) ----------
if __name__ == "__main__":
    print("🚀 Testing SimpleMemory Node in VS Code")

    # Create instance
    memory_component = SimpleMemory()

    # 1️⃣ Store a value
    print("\n--- STORE TEST ---")
    result_store = memory_component.build(key="user_name", value="Christina")
    print("Output:", result_store.content)

    # 2️⃣ Retrieve the stored value
    print("\n--- RETRIEVE TEST ---")
    result_retrieve = memory_component.build(key="user_name")
    print("Output:", result_retrieve.content)

    # 3️⃣ Try to retrieve a non-existing key
    print("\n--- MISSING KEY TEST ---")
    result_missing = memory_component.build(key="project")
    print("Output:", result_missing.content)

    # 4️⃣ Display full memory
    print("\n--- FULL MEMORY ---")
    full_memory = memory_component.get_memory()
    print("Memory contents:", full_memory.content)
