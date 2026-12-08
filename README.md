# 🤖 Day 8 – Transformers Library | Sentiment Analysis

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.15-orange?logo=pytorch)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Transformers-yellow?logo=huggingface)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project Overview

This project demonstrates **Sentiment Analysis using the Hugging Face Transformers library** and a pretrained DistilBERT model.

The application analyzes text sentences and predicts whether the sentiment is **POSITIVE** or **NEGATIVE**. It also displays the model's prediction confidence.

## 🎯 Objectives

- Understand the Hugging Face Transformers library.
- Load a pretrained DistilBERT model.
- Perform sentiment analysis using a Transformers pipeline.
- Classify multiple sentences.
- Display sentiment labels and confidence scores.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| PyTorch | Deep learning framework |
| Hugging Face Transformers | NLP model library |
| DistilBERT | Pretrained sentiment model |

## ✨ Features

- Pretrained Transformer model
- Positive and negative sentiment classification
- Multiple sentence analysis
- Confidence score display
- Simple Python implementation

## 📂 Project Structure

```text
Day8-Transformers-Library/
│
├── src/
│   └── transformer_demo.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 Sample Results

| Input Sentence | Sentiment | Confidence |
|---|---|---:|
| I love learning Artificial Intelligence! | POSITIVE | 99.97% |
| I hate wasting my time. | NEGATIVE | 59.54% |
| Python is very interesting. | POSITIVE | 99.97% |
| This project is amazing! | POSITIVE | 99.99% |

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Day8-Transformers-Library.git
```

### 2. Navigate to the Project

```bash
cd Day8-Transformers-Library
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python src/transformer_demo.py
```

**Note:** On the first run, the pretrained model is downloaded from Hugging Face. An internet connection and sufficient disk space are required.

## 🧠 Model Information

- **Model:** DistilBERT
- **Model ID:** `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- **Task:** Sentiment Analysis
- **Output:** POSITIVE / NEGATIVE

## 📚 Key Learnings

- Understanding Transformer-based NLP models.
- Working with pretrained AI models.
- Using Hugging Face pipelines.
- Performing text classification.
- Interpreting model confidence scores.

## 🚀 Future Enhancements

- Develop a Streamlit web interface.
- Allow users to enter custom sentences.
- Add CSV-based batch sentiment analysis.
- Visualize positive and negative sentiment distribution.
- Experiment with other pretrained NLP models.

## 👩‍💻 Author

**Charumathi S**

B.E. Computer Science and Engineering

- GitHub: [charumathicharu333-cpu](https://github.com/charumathicharu333-cpu)
- LinkedIn: [Charumathi Senthilkumar](https://www.linkedin.com/in/charumathi-senthilkumar-3a89bb359/)

---

⭐ If you find this project interesting, feel free to explore the repository!

**#Python #ArtificialIntelligence #NLP #Transformers #HuggingFace #PyTorch #SentimentAnalysis #MachineLearning**
