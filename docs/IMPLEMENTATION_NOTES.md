# Implementation notes

## Source provenance

The Python program was transcribed from the supplied Experiment 2 laboratory record (pages 3–10). PDF-induced line wrapping and indentation were repaired. The Colab `!pip` command was removed from the `.py` file and placed in a separate notebook setup cell using `%pip`. The notebook and Python file contain the same simulation logic. The GUI screenshot and sample text output come from page 11 of the record. The theory illustration is not redistributed because its origin/licence is unspecified. The full student record is excluded to avoid publishing personal academic identifiers.

## Running

Open `src/mobile_ipv4_handover.ipynb` in Google Colab or Jupyter and run the setup cell followed by the code cell. Alternatively install `requirements.txt` and execute the contents of `src/mobile_ipv4_handover.py` in a notebook cell. A notebook widget frontend is required for interaction.

## Scope and known limitations

- This is a state-based educational visualisation, not a packet-level Mobile IPv4 stack. Addresses, bindings, signalling and delivery messages are illustrative.
- The handover callback directly assigns the second care-of address and marks the node registered; it does not implement a separate network exchange.
- The original Send Data callback prints Foreign Agent 1 even after moving to Foreign Network 2. The topology also shows a tunnel before registration and can display a nominal CoA before allocation. Some controls permit out-of-order actions; the final result message is not gated by completion. These original behaviours are retained.
- The sample output is recorded in the report and is not a captured runtime log from this packaging process.
- No actual packet delivery, latency or packet loss measurements are claimed.

## Packaging checks

Python syntax parsing and notebook format validation passed. The interactive simulation has not been executed in this environment because IPyWidgets is unavailable.
