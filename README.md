# AI-Powered Resume Analyzer and Career Classification System

An intelligent Python-based application that analyzes resumes, predicts suitable career categories using Machine Learning, and evaluates how well a resume matches a selected job role.

## Features

- **Resume Parsing:** Extracts text from PDF and DOCX files.
- **ML Career Classification:** Predicts one of 24 career categories using TF-IDF and Cosine Similarity.
- **Skill Analysis:** Identifies available and missing technical skills.
- **Resume Scoring:** Evaluates skills, sections, and content quality.
- **Job Matching:** Calculates compatibility with selected job roles.
- **ATS Keyword Analysis:** Identifies frequently used keywords.
- **Score Visualization:** Displays resume scores through graphs.
- **Report Generation:** Saves analysis results as a text report.

## Machine Learning

- **Algorithm:** TF-IDF + Cosine Similarity
- **Dataset:** 2,482 resumes
- **Career Categories:** 24
- **Selected K value:** 7
- **Test Accuracy:** 60.49%

The model compares an uploaded resume with resumes in the training dataset and predicts the career category with the highest average similarity among its top seven matches.

## Technologies Used

- Python
- Machine Learning
- Pandas
- Tkinter
- TF-IDF
- Cosine Similarity
- PyPDF2
- python-docx

## Project Structure

```text
python-resume-analyzer/
│
├── dataset/
│   └── resume.csv
│
├── reports/
│
├── script.py
├── ml_classifier.py
├── resume_classifier.pkl
├── job_matcher.py
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install pandas python-docx PyPDF2
```

3. Make sure `resume_classifier.pkl` is present in the project folder.
4. Run the application:

```bash
python script.py
```

5. Upload a PDF or DOCX resume.
6. Select a target job role.
7. Click **Analyze Resume**.
8. View the analysis and save the report.

## Dataset Credits

This project uses the publicly available **Resume Dataset** from Kaggle.

- **Dataset:** Resume Dataset
- **Contributor:** Sneha Bhawal
- **Platform:** Kaggle
- **Dataset link:** https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset
- **Original data source:** LiveCareer.com
- **Dataset size:** 2,482 usable resumes across 24 career categories after preprocessing.

Special thanks to the dataset contributor for making this dataset available for educational and research purposes.

The dataset is used for academic and educational purposes. The preprocessing, machine learning implementation, classification system, and application development were carried out as part of this project.

## Future Enhancements

- Improve classification performance using larger and more diverse datasets.
- Add more career categories and job roles.
- Develop a web-based interface.
- Integrate advanced NLP techniques.

## Author

**Ankitha SA**
