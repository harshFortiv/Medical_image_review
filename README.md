# 🩻 Medical Image Review
### AI-Powered Medical Image Analysis and Visual Interpretation

An AI-powered medical image review application built using **Python, Streamlit, Agno and Google's Gemini API**. The application allows users to upload medical images and receive AI-generated descriptions of visible anatomical features, image quality, objective observations and questions to discuss with healthcare professionals.

The project explores the application of multimodal Large Language Models (LLMs) and computer vision capabilities in healthcare-oriented applications.

> **Disclaimer:** This application is designed strictly for educational and informational purposes. It does not diagnose medical conditions, prescribe medication, recommend treatments or replace professional medical evaluation.

---

## 📌 Table of Contents

- Overview
- Problem Statement
- Project Objectives
- Key Features
- Technology Stack
- Application Architecture
- How It Works
- AI Analysis Workflow
- Installation and Setup
- Environment Configuration
- Running the Application
- Supported Image Formats
- Project Structure
- Safety and Privacy Considerations
- Current Limitations
- Future Improvements
- Learning Outcomes
- Contributing
- License

---

## 1. Overview

Medical Image Review is a lightweight AI-powered application that uses Google's Gemini multimodal model to analyze uploaded medical images and generate structured, human-readable visual descriptions.

The application provides an interface where users can upload an image, preview it and request an AI-generated review.

Instead of attempting to diagnose diseases, the application focuses on:

- Identifying the visible anatomical region when possible.
- Describing objective visual observations.
- Highlighting image quality and limitations.
- Generating relevant questions for discussion with healthcare professionals.
- Presenting findings in understandable language.

The application uses the Agno framework to integrate the Gemini model into an AI agent workflow.

---

## 2. Problem Statement

Medical images can be difficult for individuals without medical training to understand.

Although AI models have developed strong image-understanding capabilities, their application in healthcare requires careful consideration of reliability, privacy and clinical safety.

This project explores how multimodal AI can make visual information easier to understand while maintaining clear boundaries between AI-generated observations and professional medical interpretation.

The goal is to develop an accessible educational tool that assists users in understanding visible image features without presenting AI-generated output as a clinical diagnosis.

---

## 3. Project Objectives

The primary objectives are:

1. Develop an interactive medical image upload interface.
2. Integrate Google's Gemini multimodal AI model.
3. Use the Agno framework to manage AI agent execution.
4. Generate structured descriptions of uploaded images.
5. Validate image formats and file sizes before processing.
6. Improve image orientation using EXIF metadata correction.
7. Provide clear safety warnings and privacy considerations.
8. Build a modular application that can be extended with additional AI capabilities.

---

## 4. Key Features

### 📤 Medical Image Upload

Users can upload medical images directly through the Streamlit interface.

Supported formats:
- PNG
- JPG
- JPEG
- WebP

Maximum upload size: **20 MB**

### 🤖 Gemini-Powered Image Understanding

The application integrates Google's Gemini multimodal model to process image inputs and generate contextual descriptions.

The model is configured through environment variables, allowing the model selection to be changed without modifying the main application code.

### 🧠 AI Agent Integration

The Agno framework provides the agent interface used to send instructions and image inputs to the Gemini model.

### 📊 Structured Image Review

The AI is instructed to organize its response into five sections:

1. Image type and visible anatomical region.
2. Image quality and limitations.
3. Objective visual observations.
4. Questions to discuss with a healthcare professional.
5. Plain-language summary.

### 🔍 Image Validation

The application includes:
- Image format verification.
- File size validation.
- Image decoding error handling.
- EXIF orientation correction.
- RGB image conversion.

### 🔐 Environment-Based API Configuration

Google API credentials are loaded from environment variables using `python-dotenv`.

Sensitive API credentials are not hardcoded into the application.

### ⚠️ Healthcare Safety Measures

The application explicitly instructs the AI model not to:
- Diagnose medical conditions.
- Prescribe medication.
- Recommend treatment.
- Estimate diagnostic certainty.
- Infer patient information that is not visible.
- Claim to have reviewed medical history or other imaging studies.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Google Gemini API | Multimodal image understanding |
| Agno | AI agent integration |
| Pillow (PIL) | Image processing and validation |
| Python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Source code management |

---

## 6. Application Architecture

The application follows a straightforward AI-powered image processing workflow.

```text
              USER
                |
                v
       Streamlit Interface
                |
                v
        Image Upload Module
                |
                v
       Image Validation
                |
          +-----+------+
          |            |
       Invalid       Valid
          |            |
          v            v
      Error       Image Processing
      Message     (Pillow / EXIF)
                       |
                       v
                Agno AI Agent
                       |
                       v
              Google Gemini API
                       |
                       v
              Structured Review
                       |
                       v
               Streamlit UI
                       |
                       v
                  USER
```

### Architecture Components

**1. Frontend Layer**

Streamlit provides the user interface for image uploads, previews, configuration information and displaying AI-generated results.

**2. Image Processing Layer**

Pillow handles image validation, decoding, orientation correction and conversion into RGB format.

**3. AI Agent Layer**

Agno creates the AI agent and manages the interaction between the application and the Gemini model.

**4. Multimodal AI Layer**

Google Gemini receives the image and analysis instructions and generates a structured visual description.

**5. Output Layer**

The generated response is displayed in the Streamlit interface using Markdown formatting.

---

## 7. How It Works

The application follows these steps:

**Step 1: Launch the Application**

The user opens the Streamlit application through a local browser.

**Step 2: Upload an Image**

The user selects a medical image in PNG, JPG, JPEG or WebP format.

**Step 3: Validate the Image**

The application checks:
- File size.
- Image readability.
- Supported image format.

**Step 4: Process the Image**

Pillow corrects the image orientation using EXIF metadata and converts it into RGB format.

**Step 5: Submit for AI Review**

When the user clicks the Review Image button, the application initializes an Agno agent configured with the Gemini model.

**Step 6: Generate the Review**

The image and structured analysis instructions are submitted to Gemini.

**Step 7: Display Results**

The AI-generated response is displayed in the application under the Image Review section.

---

## 8. Installation and Setup

### Prerequisites

Make sure you have:

- Python 3.10 or later.
- pip package manager.
- Git.
- Internet connectivity.
- Google AI API key.

### Clone the Repository

```bash
git clone https://github.com/harshFortiv/Medical_image_review.git
```

Navigate into the project:

```bash
cd Medical_image_review
```

### Create a Virtual Environment

**Windows PowerShell:**

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install project dependencies:

```powershell
pip install -r requirements.txt
```

---

## 9. Environment Configuration

Create a `.env` file in the root project directory.

Copy the example configuration:

```powershell
Copy-Item .env.example .env
```

Configure the following environment variables:

```env
GOOGLE_API_KEY=YOUR_GOOGLE_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.8-flash
```

Replace the API key placeholder with your own Google AI API key.

The application uses the following configuration:

| Variable | Description |
|---|---|
| GOOGLE_API_KEY | Authentication for Google's Gemini API |
| GEMINI_MODEL | Gemini model identifier |

**Important:** Never upload your `.env` file or expose your API credentials in a public repository.

---

## 10. Running the Application

After installing dependencies and configuring your API key, execute:

```powershell
streamlit run app.py
```

Streamlit will start the application and provide a local browser address.

Open the displayed address to access Medical Image Review.

---

## 11. Project Structure

```text
Medical_image_review/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .env.example
│
├── .gitignore
│
└── .env
```

### File Descriptions

| File | Responsibility |
|---|---|
| `app.py` | Main Streamlit application and AI integration |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |
| `.env.example` | Example environment configuration |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `.env` | Local API credentials and configuration |

---

## 12. Safety and Privacy Considerations

Healthcare-related AI applications require responsible implementation.

This project incorporates several safety considerations:

**No Clinical Diagnosis**

The application generates educational descriptions rather than clinical diagnoses.

**No Treatment Recommendations**

The AI is instructed not to prescribe medication or recommend treatments.

**Patient Privacy**

Users should remove personally identifiable information from images before uploading them.

**External API Processing**

Uploaded images are transmitted to Google's Gemini API for processing. Users should review applicable Google data-handling policies and organizational privacy requirements before uploading sensitive information.

**Professional Medical Interpretation**

A qualified healthcare professional must interpret the complete medical study in its clinical context.

**No Emergency Use**

This application is not designed for emergency diagnosis, medical triage or time-critical clinical decisions.

---
**Output**

<img width="1266" height="709" alt="Screenshot 2026-12-09 174039" src="https://github.com/user-attachments/assets/6508eb92-8258-4d5e-9696-11f5891aca09" />

## 13. Current Limitations

The current implementation is an initial version of the application.

Known limitations include:

- Supports standard raster image formats only.
- Does not currently support DICOM medical imaging.
- Does not provide diagnostic predictions.
- Does not maintain patient records.
- Does not provide medical image segmentation.
- Does not perform automated medical literature retrieval.
- Does not provide clinical validation or diagnostic accuracy metrics.
- Requires an active internet connection and a valid Google API key for AI processing.

---

## 14. Future Improvements

Potential directions for future development include:

| Enhancement | Objective |
|---|---|
| DICOM Support | Enable processing of standard medical imaging studies |
| Image Segmentation | Explore AI-assisted identification of image regions |
| Medical RAG | Integrate retrieval from trusted medical literature |
| Explainable AI | Improve transparency of image observations |
| Multi-Model Support | Compare different multimodal AI models |
| User Authentication | Introduce controlled user access |
| Secure Storage | Explore privacy-conscious image management |
| Cloud Deployment | Make the application accessible through a hosted environment |
| Evaluation Framework | Assess output quality, consistency and reliability |

These are proposed enhancements and are not implemented features of the current version.

---

## 15. Learning Outcomes

This project provides practical experience with:

- Building AI-powered applications using Python.
- Integrating multimodal Large Language Models.
- Working with Google's Gemini API.
- Implementing AI agents using Agno.
- Developing interactive interfaces using Streamlit.
- Processing and validating images using Pillow.
- Managing API credentials through environment variables.
- Designing structured prompts for AI applications.
- Considering responsible AI implementation in healthcare-related use cases.

---

## 16. Contributing

Contributions and suggestions are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your changes locally.
5. Submit a pull request describing your improvements.

Example:

```bash
git checkout -b feature/new-functionality
git add .
git commit -m "Add new functionality"
git push origin feature/new-functionality
```

---

## 17. License

A license has not yet been specified for this repository.

Please contact the repository owner regarding usage, modification and redistribution permissions.

---

## 👨‍💻 Project Information

**Project:** Medical Image Review  
**Repository:** [harshFortiv/Medical_image_review](https://github.com/harshFortiv/Medical_image_review)  
**Primary Language:** Python  
**Application Framework:** Streamlit  
**AI Model Integration:** Google Gemini  
**Agent Framework:** Agno  

### Project Vision

Exploring the responsible application of multimodal artificial intelligence in healthcare by making medical image information more accessible and understandable through AI-generated visual descriptions.

**Built with Python, Streamlit, Agno and Google Gemini.**
