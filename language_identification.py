# -*- coding: utf-8 -*-
"""
Created on Sat Oct 11 20:50:16 2025

@author: monis
"""

# 🔹 Advanced Hybrid Language Identification System
# Name: Monisha V | Roll No: 727823TUIT128 | Dept: IT | Academic Year: 2025-2026


import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

from langdetect import detect
import langid

from textblob import TextBlob
from googletrans import Translator



# -------------------------------
# Hybrid Detection Function
# -------------------------------

def hybrid_detect(text, model, vectorizer, translator):


    # ML Prediction

    ml_pred = model.predict(
        vectorizer.transform([text])
    )[0]



    # langdetect Prediction

    try:

        lang_langdetect = detect(text)

    except:

        lang_langdetect = "Unknown"



    # langid Prediction

    lang_langid, _ = langid.classify(text)



    # TextBlob Prediction

    try:

        blob = TextBlob(text)

        blob_lang = blob.detect_language()

    except:

        blob_lang = "Unknown"



    # Googletrans Prediction

    try:

        google_lang = translator.detect(text).lang

    except:

        google_lang = "Unknown"




    print("\n📝 Input Text:", text)

    print("🔹 ML Prediction:", ml_pred)

    print("🔹 langdetect:", lang_langdetect)

    print("🔹 langid:", lang_langid)

    print("🔹 TextBlob:", blob_lang)

    print("🔹 Googletrans:", google_lang)



    # -------------------------------
    # Convert Language Codes
    # -------------------------------


    language_map = {


        "en": "English",

        "fr": "French",

        "es": "Spanish",

        "ta": "Tamil",

        "hi": "Hindi",

        "it": "Italian",

        "no": "Norwegian"


    }



    lang_langdetect = language_map.get(

        lang_langdetect,

        lang_langdetect

    )


    lang_langid = language_map.get(

        lang_langid,

        lang_langid

    )


    google_lang = language_map.get(

        google_lang,

        google_lang

    )


    blob_lang = language_map.get(

        blob_lang,

        blob_lang

    )




    # -------------------------------
    # Weighted Hybrid Voting
    # -------------------------------


    votes = [

        ml_pred,

        ml_pred,

        lang_langdetect,

        lang_langid,

        google_lang

    ]



    final_prediction = max(

        set(votes),

        key=votes.count

    )



    print("\n✅ Final Hybrid Prediction:", final_prediction)

    print("-" * 50)




# -------------------------------
# Main Function
# -------------------------------

def main():


    print("==========================================")

    print("🧠 LANGUAGE IDENTIFICATION SYSTEM")

    print("==========================================")



    # Load Dataset

    data = pd.read_csv(

        "language_dataset.csv"

    )



    print("\n✅ Dataset loaded successfully!")

    print(

        "📊 Dataset Columns:",

        data.columns.tolist()

    )



    # Dataset Columns

    X = data["text"]

    y = data["language"]




    # -------------------------------
    # Feature Extraction
    # -------------------------------


    vectorizer = CountVectorizer(

        analyzer="char",

        ngram_range=(1,3)

    )



    X_features = vectorizer.fit_transform(X)




    # -------------------------------
    # Train Test Split
    # -------------------------------


    X_train, X_test, y_train, y_test = train_test_split(

        X_features,

        y,

        test_size=0.2,

        random_state=42

    )




    # -------------------------------
    # Model Training
    # -------------------------------


    model = MultinomialNB()



    model.fit(

        X_train,

        y_train

    )



    y_pred = model.predict(

        X_test

    )




    accuracy = accuracy_score(

        y_test,

        y_pred

    )



    print("\n🔹 Machine Learning Model Trained Successfully!")

    print(

        "🔹 Model Accuracy:",

        round(accuracy * 100, 2),

        "%"

    )




    # Translator

    translator = Translator()




    # -------------------------------
    # User Input Loop
    # -------------------------------


    while True:


        user_input = input(

            "\nEnter a sentence (or type 'exit' to quit): "

        )



        if user_input.lower() == "exit":


            print(

                "👋 Exiting program. Thank you for using the system!"

            )


            break




        hybrid_detect(

            user_input,

            model,

            vectorizer,

            translator

        )





# -------------------------------
# Run Program
# -------------------------------

if __name__ == "__main__":

    main()