"""
OLS Regression Implementation from Scratch
Using only numpy for matrix operations
"""

import numpy as np
import matplotlib.pyplot as plt
import os


class OLSRegression:
    """
    Ordinary Least Squares Regression implemented from scratch

    The OLS estimator minimizes the sum of squared residuals:
    β = (X'X)^(-1)X'y
    """

    def __init__(self):
        self.coefficients = None
        self.se = None  # Standard errors
        self.t_stats = None
        self.p_values = None
        self.r_squared = None
        self.adj_r_squared = None
        self.residuals = None
        self.fitted_values = None
        self.n = None  # Number of observations
        self.k = None  # Number of parameters (including intercept)

    def fit(self, X, y):
        """
        Fit the OLS model

        Parameters:
        -----------
        X : numpy array of shape (n, p)
            Feature matrix (without intercept)
        y : numpy array of shape (n,)
            Target variable
        """
        # Add intercept column
        n = X.shape[0]
        X_with_intercept = np.column_stack([np.ones(n), X])

        # Store dimensions
        self.n = n
        self.k = X_with_intercept.shape[1]

        # Calculate coefficients: β = (X'X)^(-1)X'y
        XtX = X_with_intercept.T @ X_with_intercept
        XtX_inv = np.linalg.inv(XtX)
        Xty = X_with_intercept.T @ y
        self.coefficients = XtX_inv @ Xty

        # Calculate fitted values and residuals
        self.fitted_values = X_with_intercept @ self.coefficients
        self.residuals = y - self.fitted_values

        # Calculate R-squared
        ss_res = np.sum(self.residuals ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        self.r_squared = 1 - (ss_res / ss_tot)

        # Calculate adjusted R-squared
        self.adj_r_squared = 1 - (1 - self.r_squared) * (n - 1) / (n - self.k)

        # Calculate standard errors
        # Var(β) = σ^2 (X'X)^(-1), where σ^2 = RSS/(n-k)
        sigma_squared = ss_res / (n - self.k)
        var_beta = sigma_squared * XtX_inv
        self.se = np.sqrt(np.diag(var_beta))

        # Calculate t-statistics
        self.t_stats = self.coefficients / self.se

        # Calculate p-values (two-tailed test)
        from scipy import stats
        self.p_values = 2 * (1 - stats.t.cdf(np.abs(self.t_stats), n - self.k))

    def predict(self, X):
        """
        Make predictions using the fitted model

        Parameters:
        -----------
        X : numpy array of shape (m, p)
            Feature matrix for prediction

        Returns:
        --------
        predictions : numpy array of shape (m,)
        """
        n = X.shape[0]
        X_with_intercept = np.column_stack([np.ones(n), X])
        return X_with_intercept @ self.coefficients

    def summary(self):
        """
        Print regression summary statistics
        """
        print("=" * 70)
        print("OLS Regression Results")
        print("=" * 70)
        print(f"Number of observations: {self.n}")
        print(f"R-squared: {self.r_squared:.4f}")
        print(f"Adjusted R-squared: {self.adj_r_squared:.4f}")
        print(f"Residual Std Error: {np.sqrt(np.sum(self.residuals**2)/(self.n-self.k)):.4f}")
        print("=" * 70)
        print(f"{'Variable':<15} {'Coef':>10} {'Std Err':>10} {'t':>10} {'P>|t|':>10}")
        print("-" * 70)

        var_names = ['Intercept'] + [f'X{i}' for i in range(1, self.k)]
        for i, var_name in enumerate(var_names):
            print(f"{var_name:<15} {self.coefficients[i]:>10.4f} {self.se[i]:>10.4f} "
                  f"{self.t_stats[i]:>10.4f} {self.p_values[i]:>10.4f}")
        print("=" * 70)


def generate_dummy_data(n=100, p=3, seed=42):
    """
    Generate dummy data for regression

    Parameters:
    -----------
    n : int
        Number of observations
    p : int
        Number of features (excluding intercept)
    seed : int
        Random seed for reproducibility

    Returns:
    --------
    X : numpy array of shape (n, p)
        Feature matrix
    y : numpy array of shape (n,)
        Target variable
    true_coefficients : numpy array
        True coefficients used to generate y
    """
    np.random.seed(seed)

    # Generate random features
    X = np.random.randn(n, p)

    # Generate true coefficients
    true_intercept = 5.0
    true_coefficients = np.array([2.5, -1.5, 3.0])

    # Generate target variable with some noise
    y = true_intercept + X @ true_coefficients + np.random.randn(n) * 2

    return X, y, np.concatenate([[true_intercept], true_coefficients])


def create_coefficient_plot(coefficients, se, var_names, output_path):
    """
    Create a coefficient plot with confidence intervals

    Parameters:
    -----------
    coefficients : numpy array
        Estimated coefficients
    se : numpy array
        Standard errors of coefficients
    var_names : list
        Variable names
    output_path : str
        Path to save the plot
    """
    # Calculate 95% confidence intervals
    ci_lower = coefficients - 1.96 * se
    ci_upper = coefficients + 1.96 * se

    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))

    y_pos = np.arange(len(var_names))

    # Plot coefficients as points
    ax.scatter(coefficients, y_pos, s=100, color='blue', zorder=3, label='Coefficient')

    # Plot confidence intervals as horizontal lines
    for i in range(len(var_names)):
        ax.plot([ci_lower[i], ci_upper[i]], [y_pos[i], y_pos[i]],
                'k-', linewidth=2, zorder=2)

    # Add vertical line at zero
    ax.axvline(x=0, color='red', linestyle='--', linewidth=1, alpha=0.7)

    # Customize plot
    ax.set_yticks(y_pos)
    ax.set_yticklabels(var_names)
    ax.set_xlabel('Coefficient Value', fontsize=12)
    ax.set_ylabel('Variable', fontsize=12)
    ax.set_title('Coefficient Plot with 95% Confidence Intervals', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    ax.legend()

    # Adjust layout and save
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nCoefficient plot saved to: {output_path}")
    plt.close()


def main():
    """
    Main function to run the regression analysis
    """
    print("=" * 70)
    print("OLS Regression from Scratch - Dummy Data Example")
    print("=" * 70)
    print()

    # Set paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    input_dir = os.path.join(project_dir, 'input')
    output_dir = os.path.join(project_dir, 'output')

    # Generate dummy data
    print("Generating dummy data...")
    n_obs = 100
    n_features = 3
    X, y, true_coefs = generate_dummy_data(n=n_obs, p=n_features, seed=42)

    print(f"Generated {n_obs} observations with {n_features} features")
    print(f"True coefficients: {true_coefs}")
    print()

    # Save dummy data
    np.savetxt(os.path.join(input_dir, 'X_data.csv'), X, delimiter=',',
               header='X1,X2,X3', comments='')
    np.savetxt(os.path.join(input_dir, 'y_data.csv'), y, delimiter=',',
               header='y', comments='')
    print(f"Data saved to {input_dir}/")
    print()

    # Fit OLS model
    print("Fitting OLS regression model...")
    model = OLSRegression()
    model.fit(X, y)
    print()

    # Print summary
    model.summary()
    print()

    # Create coefficient plot
    var_names = ['Intercept', 'X1', 'X2', 'X3']
    output_path = os.path.join(output_dir, 'coefficient_plot.png')
    create_coefficient_plot(model.coefficients, model.se, var_names, output_path)

    # Save regression results to text file
    results_path = os.path.join(output_dir, 'regression_results.txt')
    with open(results_path, 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("OLS Regression Results\n")
        f.write("=" * 70 + "\n")
        f.write(f"Number of observations: {model.n}\n")
        f.write(f"R-squared: {model.r_squared:.4f}\n")
        f.write(f"Adjusted R-squared: {model.adj_r_squared:.4f}\n")
        f.write(f"Residual Std Error: {np.sqrt(np.sum(model.residuals**2)/(model.n-model.k)):.4f}\n")
        f.write("=" * 70 + "\n")
        f.write(f"{'Variable':<15} {'Coef':>10} {'Std Err':>10} {'t':>10} {'P>|t|':>10}\n")
        f.write("-" * 70 + "\n")

        for i, var_name in enumerate(var_names):
            f.write(f"{var_name:<15} {model.coefficients[i]:>10.4f} {model.se[i]:>10.4f} "
                    f"{model.t_stats[i]:>10.4f} {model.p_values[i]:>10.4f}\n")
        f.write("=" * 70 + "\n")
        f.write("\nTrue coefficients used to generate data:\n")
        for i, var_name in enumerate(var_names):
            f.write(f"{var_name}: {true_coefs[i]:.4f}\n")

    print(f"Regression results saved to: {results_path}")
    print()
    print("Analysis complete!")


if __name__ == "__main__":
    main()
