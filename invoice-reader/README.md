# Invoice Reader

This project is designed to read and extract data from invoices in PDF and XML formats using the Google AI SDK. It provides a structured approach to handle different invoice formats and utilizes advanced AI capabilities for data extraction.

## Project Structure

```
invoice-reader
├── src
│   ├── main.py          # Entry point of the application
│   ├── pdf_reader.py    # Handles PDF invoice reading and data extraction
│   ├── xml_reader.py    # Handles XML invoice reading and data extraction
│   ├── google_ai_sdk.py # Interacts with the Google AI SDK for text and image analysis
│   └── utils.py         # Utility functions for common tasks
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
└── .gitignore            # Files to ignore in version control
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd invoice-reader
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:
```
python src/main.py
```

## Main Components

- **PdfReader**: A class responsible for reading PDF files and extracting relevant invoice information.
- **XmlReader**: A class that handles XML file reading and data extraction.
- **GoogleAISDK**: A class that provides methods to interact with the Google AI SDK for analyzing text and images.
- **Utils**: A collection of utility functions to assist with file handling, logging, and data formatting.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.