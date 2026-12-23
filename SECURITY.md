# Security boundaries

Report concerns through [private reporting](https://github.com/Mustafa-elsherif/RigSift/security/advisories/new). Use synthetic examples. Do not submit plant files, network addresses, credentials or proprietary readings.

The public demo serves only derived UCI data and fixed web assets. The browser performs local ranking and downloads JSON. The MCP server reads the bundled evidence via stdio and has no tool accepting a file path, equipment instruction or URL. A client may send tool output to its provider.

Only the local CLI accepts a custom JSON file. It checks size, channel keys, shape, type, finite values and within-second deviations. These checks cannot verify sensor calibration, operating limits or domain compatibility. Use a private working directory. Never place facility data under web/. Load weights only from a trusted release and verify the supplied hashes. Models use safetensors and NumPy arrays with pickle disabled.

This is an offline research project. There is no PLC integration, interlock, fault alarm, automated maintenance scheduling or validated operating envelope. Do not connect it to control infrastructure.
