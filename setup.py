from setuptools import setup, find_packages

setup(
    name="credit_score",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "streamlit",
        "matplotlib",
        "shap"
    ],
    entry_points={
        "console_scripts": [
            # This means: when user types `credit_score`, run streamlitfrontend.run()
            "credit_score=credit_score.streamlitfrontend:run",
        ],
    },
)