caLOWrie – Calorie Monitoring & Prediction App

A machine learning-based mobile application developed to help users monitor their daily calorie intake, track eating habits, and predict future calorie consumption.

Features

- Food Logging: Search and manually log food with serving quantities.
- Calorie Monitoring: Track daily calorie intake and nutritional information.
- Food Recognition: Identify food using a CNN-based image recognition model.
- Calorie Prediction: Predict future calorie intake using Linear Regression.
- Dietary Insights: Provide feedback based on users' calorie intake.
- **Goal Management:** Set and monitor daily calorie goals.
- **Dashboard:** View daily summaries and calorie trends.

## Technologies Used

| Area | Technologies |
|---|---|
| Mobile Development | Flutter, Dart |
| Backend Development | Python, Flask |
| Database | MySQL |
| Machine Learning | TensorFlow, Keras, Scikit-learn |
| Authentication | JWT, bcrypt |
| API Testing | Postman, pytest |

## Testing

- **pytest:** Automated backend testing.
- **Postman:** REST API testing.
- **Test coverage:** Food calorie lookup, CNN food image prediction, calorie recommendations, and future calorie intake prediction.
- **Run tests:** `python -m pytest tests -v`

## Project Structure

- `lib/` – Flutter frontend application.
- `backend/` – Flask REST API and backend services.
- `backend/ml/` – Machine learning models and related files.
- `food_model.h5` – Trained CNN model.

## Getting Started

### Prerequisites
- Flutter SDK
- Python 3.9+
- MySQL
- Android Studio or VS Code

### Setup

1. Clone the repository.
2. Install Flutter dependencies using `flutter pub get`.
3. Install backend dependencies using `pip install -r requirements.txt`.
4. Configure the database and backend environment variables.
5. Start the Flask backend.
6. Run the Flutter application using `flutter run`.

## Purpose

This project demonstrates the integration of mobile application development, REST API development, database management and machine learning for calorie monitoring and prediction.
