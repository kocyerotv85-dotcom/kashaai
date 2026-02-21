# APK Signer

This script is responsible for signing APK files using the specified keystore.

## Requirements
- Python 3.x
- `signapk` utility

## Usage
```bash
python apk_signer.py <path_to_apk> <path_to_keystore> <keystore_password> <key_alias> <key_password>
```

## Example
```bash
python apk_signer.py my_app.apk my_keystore.jks my_keystore_password my_alias my_key_password
```