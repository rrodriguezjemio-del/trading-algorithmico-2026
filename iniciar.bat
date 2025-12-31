# 1. Actualizar pip
python -m pip install --upgrade pip

# 2. Instalar librerías base
pip install yfinance pandas numpy matplotlib plotly

# 3. Instalar herramientas de desarrollo
pip install jupyter notebook ipython

# 4. Para trading (instalaremos más específico luego)
pip install ta-lib  # Si falla en Windows, usaremos pandas-ta
pip install pandas-ta  # Alternativa

# 5. Para visualización
pip install seaborn