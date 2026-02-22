import joblib
import numpy as np

# Load trained model
model = joblib.load("best_model.pkl")

print("Enter house details")

area = int(input("Area (sqft): "))
bedrooms = int(input("Bedrooms: "))
bathrooms = int(input("Bathrooms: "))
stories = int(input("Stories: "))
mainroad = int(input("Main road (1=yes, 0=no): "))
guestroom = int(input("Guest room (1=yes, 0=no): "))
airconditioning = int(input("Air conditioning (1=yes, 0=no): "))

features = np.array([[area, bedrooms, bathrooms, stories,
                      mainroad, guestroom, airconditioning]])

price = model.predict(features)

print("Estimated House Price:", int(price[0]))