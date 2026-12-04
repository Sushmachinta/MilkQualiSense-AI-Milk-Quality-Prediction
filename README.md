# MilkQualiSense – AI-Based Milk Quality and Adulteration Detection System

## Overview

MilkQualiSense is a Machine Learning-based web application designed to predict milk quality and identify possible milk adulteration using various physical and chemical properties of milk.

The application provides a user-friendly interface where users can enter milk parameters and receive predictions about milk quality and possible adulteration. It also supports generating downloadable PDF reports and QR-code-based batch verification.

## Features

- **Milk Quality Prediction:** Predicts milk quality as Low, Medium, or High.
- **Adulteration Detection:** Identifies potential adulteration using a Machine Learning model.
- **Multiple ML Algorithms:** Includes K-Nearest Neighbors (KNN), Decision Tree, Random Forest, Logistic Regression, and Support Vector Classifier (SVC).
- **User Authentication:** Provides user registration and login functionality.
- **Explainable AI:** Uses SHAP-based explanations to help interpret model predictions.
- **PDF Report Generation:** Generates downloadable milk quality reports.
- **QR Code Verification:** Supports batch verification through QR codes.
- **Database Integration:** Uses SQLite for database management.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Explainable AI | SHAP |
| Database | SQLite, Flask-SQLAlchemy |
| Visualization | Matplotlib |
| Report Generation | ReportLab |

## Machine Learning Algorithms

The project includes the following classification algorithms:

1. K-Nearest Neighbors (KNN)
2. Decision Tree Classifier
3. Random Forest Classifier
4. Logistic Regression
5. Support Vector Classifier (SVC)

The application uses a saved trained model for milk quality prediction and a separate model for adulteration detection.

## Input Parameters

The application uses the following milk characteristics:

- pH
- Temperature
- Taste
- Odor
- Fat
- Turbidity
- Colour


## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/MilkQualiSense-AI-Milk-Quality-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd milk_quality_analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r MilkQualiSense/requirements.txt
```

### 6. Run the Application

From the `milk_quality_analysis` folder, execute:

```bash
python MilkQualiSense/run.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## Application Workflow

1. Register or log in to the application.
2. Navigate to the milk prediction page.
3. Enter the required milk parameters.
4. Submit the input data.
5. View the predicted milk quality and adulteration result.
6. Generate a PDF report.
7. Use the QR code to access batch verification information.

## Future Enhancements

- Real-time milk quality monitoring using IoT sensors.
- SMS alerts for potentially adulterated milk.
- Milk spoilage time estimation.
- Improved prediction accuracy using larger and diverse datasets.
- Integration with milk collection centres.

## Project Objective

The main objective of MilkQualiSense is to use Artificial Intelligence and Machine Learning to support milk quality assessment and help identify potential adulteration, making milk quality monitoring more accessible and efficient.

---

**Developed using Python, Flask, Machine Learning, and SQLite.**
