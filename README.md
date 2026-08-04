# 🧠 Advanced Hybrid Language Identification System

## 📌 Project Overview

The **Advanced Hybrid Language Identification System** is an NLP-based application that automatically identifies the language of a given text input.

This project uses a **hybrid approach** by combining Machine Learning and Natural Language Processing (NLP) techniques to improve language detection reliability.

The system combines predictions from multiple language identification methods:

- Machine Learning Model
- langdetect
- langid
- TextBlob
- Googletrans Translator

A weighted voting mechanism is used to generate the final language prediction.


---

## 👩‍💻 Project Information

**Project Title:** Advanced Hybrid Language Identification System  

**Developed By:** Monisha V  

**Roll No:** 727823TUIT128  

**Department:** Information Technology  

**Academic Year:** 2025-2026  


---

# 🚀 Features

- Automatic language identification from text input
- Supports multilingual text detection
- Character-level feature extraction
- Machine Learning based classification
- Hybrid NLP-based verification
- Real-time language prediction
- Combines multiple language detection techniques


---

# 🛠️ Technologies Used

## Programming Language

- Python


## Machine Learning

- Scikit-learn
- Multinomial Naive Bayes


## Natural Language Processing

- langdetect
- langid
- TextBlob
- Googletrans


## Data Processing

- Pandas


---

# 📂 Project Structure

```
Language-Identification-System

│
├── language_identification.py
│
├── language_dataset.csv
│
├── Language_Identification_System_Report.pdf
│
└── README.md

```


---

# 📊 Dataset Description

The project uses the dataset:

```
language_dataset.csv
```

The dataset contains two columns:

| Column | Description |
|--------|-------------|
| text | Input text samples |
| language | Corresponding language label |


Example:

| text | language |
|------|----------|
| Hello, how are you? | English |
| Bonjour mon ami | French |
| Hola amigo | Spanish |
| வணக்கம் உலகம் | Tamil |


---

# ⚙️ Working Methodology

## 1. Dataset Loading

The language dataset is loaded using the Pandas library.

```python
data = pd.read_csv("language_dataset.csv")
```


---

## 2. Feature Extraction

Character-level features are extracted using:

```
CountVectorizer
```

Configuration:

```python
analyzer = 'char'

ngram_range = (1,3)
```

The extracted text features are converted into numerical representations for Machine Learning.


---

## 3. Machine Learning Model

The extracted features are classified using:

```
Multinomial Naive Bayes
```

The model learns language patterns from training data and predicts the language of new text.


---

## 4. Hybrid Language Detection

The system performs language identification using:

### Machine Learning Prediction

Uses the trained Naive Bayes classifier.


### langdetect

Provides statistical language detection.


### langid

Identifies language using a pre-trained language model.


### TextBlob

Performs NLP-based language detection.


### Googletrans

Uses Google Translator language detection.


---

## 5. Final Prediction

The outputs from multiple detection methods are combined using a weighted voting approach.

The Machine Learning prediction is given higher priority to improve prediction reliability.

The final output represents the detected language.


---

# ▶️ Installation and Execution

## Step 1: Install Required Libraries

Run the following command:

```bash
pip install pandas scikit-learn langdetect langid textblob googletrans==4.0.0-rc1
```


---

## Step 2: Clone Repository

```bash
git clone https://github.com/monishavi/Language-Identification-System
```


---

## Step 3: Open Project Folder

```bash
cd Language-Identification-System
```


---

## Step 4: Run Python Program

```bash
python language_identification.py
```


---

# 🖥️ Sample Execution

### Input

```
Hello Everyone
```


### Output

```
📝 Input Text: Hello Everyone

🔹 ML Prediction: English

🔹 langdetect: no

🔹 langid: it

🔹 Googletrans: en

✅ Final Hybrid Prediction: English
```


---

# 📈 Model Performance

The performance of the model depends on the size and quality of the training dataset.

Current implementation uses:

- Character-level text feature extraction
- Multinomial Naive Bayes classification
- Multiple NLP-based verification methods
- Weighted hybrid voting


The accuracy can be improved by increasing the dataset size and adding more language samples.


---

# 🔮 Future Enhancements

- Increase dataset size with more languages
- Implement Deep Learning models such as LSTM and Transformers
- Develop a web application using Flask/FastAPI
- Deploy the model using cloud platforms
- Add speech-based language identification
- Support real-time translation


---

# 🎯 Applications

This system can be used in:

- Chatbots
- Translation applications
- Customer support systems
- Multilingual search engines
- Social media text analysis
- Automatic language detection systems


---

# ✅ Conclusion

The **Advanced Hybrid Language Identification System** successfully detects the language of a given text input by combining Machine Learning and NLP-based approaches.

The hybrid voting mechanism improves reliability by considering predictions from multiple language detection techniques instead of depending on a single model.

This project demonstrates the application of Artificial Intelligence and Natural Language Processing for multilingual text analysis.
