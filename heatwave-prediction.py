from sklearn.tree import DecisionTreeClassifier

X = [
    [30, 70, 1],
    [25, 60, 0],  
    [35, 80, 1],  
    [20, 50, 0],  
    [40, 90, 1],  
]

y = [1, 0, 1, 0, 1]  

model = DecisionTreeClassifier()
model.fit(X, y)

input_data = [[32, 75, 1]]
prediction = model.predict(input_data)

print("Prediction (1 for heatwave, 0 for no heatwave):", prediction[0])