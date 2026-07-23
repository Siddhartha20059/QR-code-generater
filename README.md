# QR Code Generator

A simple Python project that generates QR codes from any URL entered by the user. The generated QR code is saved as an image file on the local system.

## Features

- Generate QR codes from URLs
- Saves the QR code as a PNG image
- Simple and easy-to-use command-line application

## Technologies Used

- Python
- qrcode
- Pillow

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/QR-Code-Generator.git
```

2. Navigate to the project directory

```bash
cd QR-Code-Generator
```

3. Install the required packages

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python main.py
```

Enter a URL when prompted:

```
ENTER THE URL:
```

The QR code image will be generated and saved to the specified file path.

## Example

**Input**

```
https://github.com
```

**Output**

```
QRCode is Generated!
```

A PNG QR code image is created.

## Project Structure

```
QR-Code-Generator/
│── main.py
│── requirements.txt
│── README.md
```

## Future Improvements

- Generate QR codes for text, email, and phone numbers
- Allow users to choose the save location
- Build a GUI using Tkinter
- Add custom colors and logos

## Author

**Kanike Siddhartha**