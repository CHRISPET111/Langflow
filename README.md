# Custom Langflow components

Two small custom components for [Langflow](https://github.com/langflow-ai/langflow), plus an example JSON payload.

| File | What it is |
|---|---|
| `memory_node.py` | **Simple Memory.** Stores a value under a key, or reads it back. The values live in the process memory shared by all instances, so they are lost when Langflow restarts. |
| `specific_value_displayer.py` | **Specific Value Displayer.** Reads a nested value from incoming data by following up to 5 keys (level 1 to level 5). |
| `Json-Format.json` | An example nested message payload to test the value displayer. |

## Use

In Langflow, add a **Custom Component** to a flow and paste the contents of one of the `.py` files into it. Connect its input and output like any other node.

## Notes

- Tested only by loading the files in Langflow. There are no automated tests.
- Simple Memory is not saved to disk and is not safe for secrets or for several users at once.
