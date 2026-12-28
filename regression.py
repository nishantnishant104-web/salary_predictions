

# y = mx + b

# m 
# b 

# m = sum_p_d / sum_square_d_x
# b = mean_y - (m * mean_x)

# we will build fit method

# predcit -> 
import numpy as np

x = np.random.randint(1, 20, 10)

y = np.random.randint(20000, 50000, 10)


class LinearRegression:
    coffe_ = None
    intercept = None
    def fit(self, x, y):
        mean_x = x.mean()
        mean_y = y.mean()

        d_x = x - mean_x
        d_y = y - mean_y
        p_d = d_x * d_y
        s_p_d = p_d.sum()
        s_s_d_x = (d_x ** 2).sum()
        coffe_ = s_p_d / s_s_d_x
        self.mean_x = mean_x
        self.mean_y = mean_y
        self.coffe_ = coffe_
        # b = mean_y - (m * mean_x)
        intercept = self.mean_y - (self.coffe_ * self.mean_x)
        self.intercept = intercept

    def predict(self, x):
        # y = mx + b
        return np.array(self.coffe_ * x + self.intercept)

# obj = LinearRegression()
# import pandas as pd

# data = pd.read_csv("C:\\Users\\Nishant\\OneDrive\\Desktop\\PYTHON\\cbitss\\ML\\simplelinearregression.csv")

# # mean =obj.coffi__(data["YearsExperience"],data["Salary"])
# obj.fit(data["YearsExperience"],data["Salary"])
# print(obj.predict(5))


