# SLR_r2

Python implementation of Simple Linear Regression (SLR) built from scratch using NumPy. This project demonstrates how regression coefficients are calculated manually, how a model fits data, and how performance is evaluated using the R² (coefficient of determination) metric.

Rather than relying on built-in machine learning models, this repository focuses on understanding the core mechanics behind linear regression and how model accuracy can be evaluated, especially on test data.

## Features

The project includes functions for:

- computing regression coefficients manually (b0 and b1)
- generating predicted values (ŷ)
- visualizing data with the regression line
- calculating model performance using R²
- evaluating how well the model explains variance in the data
- applying R² to assess model performance on new (test) data

## Example data

```python
Age = np.array([43,21,25,42,57,59,35,15,55,50,65,10,45,35])
Glucose = np.array([99,65,79,75,87,81,80,80,90,70,95,67,90,82])
