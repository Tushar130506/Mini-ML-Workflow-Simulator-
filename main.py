from data_loader import dataLoader
from simple_model import SimpleMode

data_Loader = dataLoader()
data = data_Loader.get_data()
model = SimpleMode()
model.train(data)

test_value = [10, 12 , 13, 14, 15, 17, 18, 19, 20, 22]
for val in test_value:
    prediction = model.predict(val)
    print(f"Value: {val}, Prediction: {prediction}")
