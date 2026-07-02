from utils import *
from preprocess import *
from train import *


X_new = X_test[0]
prediction = model.predict(X_new)
print(prediction)

if(prediction[0] == 0):
    print('The new is Real')
else:
    print('The news is fake')

print(Y_test[0])