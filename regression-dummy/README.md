# OLS Regression from Scratch

This project implements Ordinary Least Squares (OLS) regression from scratch using only NumPy for matrix operations. It includes dummy data generation, regression analysis, and visualization through coefficient plots.

## Overview

The implementation demonstrates the core mathematical concepts behind OLS regression without relying on pre-built statistical libraries like statsmodels or scikit-learn. This is a pedagogical example showing how regression coefficients, standard errors, and statistical tests are calculated from first principles.

## Project Structure

```
regression-dummy/
├── input/              # Input data files
│   ├── X_data.csv     # Feature matrix (3 variables, 100 observations)
│   └── y_data.csv     # Target variable
├── script/            # Python scripts
│   └── ols_regression.py
├── output/            # Analysis results
│   ├── coefficient_plot.png     # Coefficient plot with confidence intervals
│   └── regression_results.txt   # Detailed regression output
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## Implementation Details

### OLS Estimator

The OLS estimator minimizes the sum of squared residuals and is calculated as:

```
β = (X'X)^(-1)X'y
```

Where:
- `β` = coefficient vector
- `X` = design matrix (with intercept)
- `y` = target variable

### Features

1. **Coefficient Estimation**: Calculates regression coefficients using matrix algebra
2. **Standard Errors**: Computes standard errors using the variance-covariance matrix
3. **Statistical Tests**: Calculates t-statistics and p-values for hypothesis testing
4. **Model Fit**: Provides R-squared and adjusted R-squared statistics
5. **Visualization**: Creates coefficient plots with 95% confidence intervals

### Mathematical Formulas Implemented

- **Coefficients**: `β = (X'X)^(-1)X'y`
- **Residuals**: `e = y - Xβ`
- **Residual Standard Error**: `σ = sqrt(RSS/(n-k))`
- **Variance-Covariance Matrix**: `Var(β) = σ^2(X'X)^(-1)`
- **Standard Errors**: `SE(β) = sqrt(diag(Var(β)))`
- **t-statistics**: `t = β / SE(β)`
- **R-squared**: `R² = 1 - (RSS/TSS)`
- **Adjusted R-squared**: `R̄² = 1 - (1-R²)(n-1)/(n-k)`

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Requirements:
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- scipy >= 1.7.0

## Usage

Run the regression analysis:

```bash
cd regression-dummy
python script/ols_regression.py
```

The script will:
1. Generate dummy data (100 observations, 3 features)
2. Save data to the `input/` directory
3. Fit an OLS regression model
4. Print regression summary to console
5. Save coefficient plot to `output/coefficient_plot.png`
6. Save detailed results to `output/regression_results.txt`

## Results

### Regression Summary

```
======================================================================
OLS Regression Results
======================================================================
Number of observations: 100
R-squared: 0.8383
Adjusted R-squared: 0.8332
Residual Std Error: 1.7757
======================================================================
Variable              Coef    Std Err          t      P>|t|
----------------------------------------------------------------------
Intercept           5.2257     0.1819    28.7286     0.0000
X1                  2.3447     0.2184    10.7345     0.0000
X2                 -1.5999     0.1841    -8.6918     0.0000
X3                  2.7848     0.1629    17.0910     0.0000
======================================================================
```

### True vs. Estimated Coefficients

The dummy data was generated with the following true coefficients:

| Variable  | True Coef | Estimated Coef | Difference |
|-----------|-----------|----------------|------------|
| Intercept | 5.0000    | 5.2257        | +0.2257    |
| X1        | 2.5000    | 2.3447        | -0.1553    |
| X2        | -1.5000   | -1.5999       | -0.0999    |
| X3        | 3.0000    | 2.7848        | -0.2152    |

The estimated coefficients are very close to the true values, with differences due to random noise in the data generation process. All coefficients are statistically significant (p < 0.001).

### Model Fit

- **R-squared**: 0.8383 (83.83% of variance explained)
- **Adjusted R-squared**: 0.8332
- The high R² indicates excellent model fit, as expected for data generated with known coefficients

## Visualization

The coefficient plot (`output/coefficient_plot.png`) displays:
- Point estimates for each coefficient (blue dots)
- 95% confidence intervals (horizontal black lines)
- Reference line at zero (red dashed line)

All confidence intervals exclude zero, confirming statistical significance of all predictors.

## Code Structure

### Main Classes and Functions

**`OLSRegression` class**:
- `fit(X, y)`: Fits the OLS model
- `predict(X)`: Makes predictions using the fitted model
- `summary()`: Prints regression summary statistics

**Helper functions**:
- `generate_dummy_data()`: Creates synthetic regression data
- `create_coefficient_plot()`: Generates visualization of coefficients

## Educational Value

This implementation is valuable for:
1. Understanding the mathematical foundations of OLS regression
2. Learning matrix algebra applications in statistics
3. Seeing how statistical software calculates regression results
4. Comparing hand-calculated results with library implementations

## Limitations

This implementation is for educational purposes. For production use, consider:
- Numerical stability issues with matrix inversion
- Multicollinearity detection
- Heteroskedasticity-robust standard errors
- Regularization techniques (Ridge, Lasso)
- Missing data handling

Use established libraries like `statsmodels` or `scikit-learn` for production regression analysis.

## References

- Wooldridge, J. M. (2015). Introductory Econometrics: A Modern Approach
- Greene, W. H. (2017). Econometric Analysis
- Davidson, R., & MacKinnon, J. G. (2004). Econometric Theory and Methods

## License

This is a demonstration project for educational purposes.
