# Motor Ambiental

**Environmental Document Processing and Information Extraction Tool**

Motor Ambiental is a Python-based software project designed to automate the extraction, identification, and structuring of information from environmental administrative documents, such as resolutions and technical documents.

The project aims to reduce manual document processing and transform unstructured PDF content into structured information that can be reviewed and exported to spreadsheet formats.

## Project Objectives

- Automate the extraction of text from environmental PDF documents.
- Identify relevant document metadata.
- Recognize hierarchical structures within administrative documents.
- Organize extracted information into structured records.
- Facilitate the review and reuse of extracted information.

## Current Features

- **PDF Processing:** Text extraction from PDF documents.
- **Metadata Extraction:** Identification of environmental authority, administrative act, and document date.
- **Structure Recognition:** Detection and classification of articles, numerals, literals, sub-indices, and paragraphs.
- **Text Processing:** Text normalization and pattern recognition using regular expressions.
- **Structured Output:** Organization of extracted information into records suitable for spreadsheet export.
- **Modular Architecture:** Separation of document processing, metadata extraction, and structural parsing functionalities.

## Technologies

- Python
- Regular Expressions (RegEx)
- PyMuPDF
- PDF text processing
- Excel-oriented data structuring

## How It Works

The current processing workflow follows these general stages:

1. Load a PDF document.
2. Extract its textual content.
3. Identify relevant metadata.
4. Normalize and process the extracted text.
5. Detect hierarchical document structures.
6. Organize the information into structured records.
7. Prepare the results for spreadsheet export.

## Development Status

Motor Ambiental is currently an evolving prototype.

The document extraction and structural parsing components have been implemented and tested with environmental administrative documents. The parser is still being improved to handle more complex document layouts and structures.

**Future development goals:**

- Improve compatibility with complex PDF documents and tables.
- Expand document structure recognition.
- Implement intelligent document classification and analysis using AI.
- Develop compliance tracking and information analysis features.

AI-based document analysis is part of the roadmap and is not yet implemented.

## Author

**Damian Alejandro Trujillo Gonzalez**

Biomedical Engineer | Python Developer | Data Analysis and Machine Learning Enthusiast

[GitHub Profile](https://github.com/datrujillog1)

---

*This project is independently developed as a practical application of Python programming, document processing, text analysis, and software development.*
