📧 AI Email Spam Detector

An intelligent Machine Learning–based email classification system that automatically detects spam emails and assigns priority levels to legitimate emails, helping users manage inboxes efficiently.

🚀 Project Overview

Email overload is a common problem. This project uses Natural Language Processing (NLP) and Machine Learning algorithms to:

✅ Classify emails as Spam or Ham (Not Spam)

✅ Assign priority levels to important emails

✅ Improve productivity by filtering irrelevant messages

The system is designed with scalability and real-world usage in mind.

🧠 Key Features

Text preprocessing using NLP techniques

Spam vs Ham classification

Priority prediction for non-spam emails

Trained and evaluated using real-world email data

Modular and extensible codebase

🛠️ Tech Stack

Programming Language: Python

Libraries & Tools:

Pandas

NumPy

Scikit-learn

NLTK / spaCy

Matplotlib / Seaborn (for analysis)

Version Control: Git & GitHub

📂 Project Structure
AI-Email-Spam-Detector/
│
├── dataset/
│   └── (dataset not included – see Dataset section)
│
├── notebooks/
│   └── EDA_and_Model_Training.ipynb
│
├── src/
│   ├── preprocess.py
│   ├── train_model.py
│   └── predict.py
│
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE

📊 Dataset

Due to GitHub file size limitations, the dataset is not included in this repository.

📥 Download Dataset

You can download the dataset from:

Kaggle (example):
https://www.kaggle.com/datasets/wcukierski/enron-email-dataset

📁 Dataset Setup

After downloading, place the file here:

dataset/spam_ham_dataset.csv


⚠️ Make sure the dataset file name matches the expected name in the code.

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/arshadevu2006-cloud/AI-Email-Spam-Detector.git
cd AI-Email-Spam-Detector

2️⃣ Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Usage
Train the model
python src/train_model.py

Predict email class
python src/predict.py

📈 Model Performance

Accuracy, Precision, Recall, and F1-score are evaluated

Confusion matrix used for performance analysis

Results may vary depending on dataset size and preprocessing

🔮 Future Enhancements

Web-based UI (Flask / Streamlit)

Multi-class email categorization

Deep Learning models (LSTM, BERT)

Real-time email integration

🤝 Contributing

Contributions are welcome!
Feel free to fork this repository and submit a pull request.

📜 License

This project is licensed under the MIT License.

👤 Author

Arsha.D
📌 AI & Machine Learning Enthusiast
