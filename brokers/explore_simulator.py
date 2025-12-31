# explore_simulator.py - ANÁLISIS DE ACTIVOS (VERSIÓN CORREGIDA)
import yfinance as yf
import pandas as pd
import numpy as np

def analyze_multiple_assets():
    """Analiza varios activos simultáneamente - VERSIÓN CORREGIDA"""
    print("📊 ANÁLISIS DE ACTIVOS PARA EL CURSO")
    print("=" * 50)
    
    assets = {
        "SPY": "ETF S&P 500",
        "MSTR": "MicroStrategy (Bitcoin play)", 
        "BTC-USD": "Bitcoin",
        "QQQ": "ETF Nasdaq 100",
        "AAPL": "Apple Inc"
    }
    
    for ticker, description in assets.items():
        try:
            # Descargar datos - FORMA ROBUSTA
            data = yf.download(ticker, period="1mo", progress=False)
            
            if data.empty:
                print(f"⚠️  {ticker}: No se obtuvieron datos")
                continue
            
            # Asegurarnos de que estamos trabajando con una Serie simple
            close_prices = data['Close']
            
            # Si es DataFrame con una columna, convertir a Serie
            if isinstance(close_prices, pd.DataFrame):
                close_prices = close_prices.iloc[:, 0]
            
            # Si es Serie, proceder
            if isinstance(close_prices, pd.Series):
                # Obtener primer y último precio como números (float)
                first_price = float(close_prices.iloc[0])
                current_price = float(close_prices.iloc[-1])
                
                # Calcular cambio porcentual
                if first_price > 0:
                    change = ((current_price - first_price) / first_price) * 100
                else:
                    change = 0
                
                # Calcular volumen promedio
                volume_data = data['Volume']
                if isinstance(volume_data, pd.DataFrame):
                    volume_data = volume_data.iloc[:, 0]
                
                avg_volume = float(volume_data.mean()) if not volume_data.empty else 0
                
                print(f"{ticker:<8} {description:<30}")
                print(f"  Precio: ${current_price:8.2f} | Cambio 1 mes: {change:6.2f}%")
                print(f"  Volumen promedio: {int(avg_volume):,}")
                print()
            else:
                print(f"❌ {ticker}: Formato de datos inesperado")
                
        except Exception as e:
            print(f"❌ Error con {ticker}: {type(e).__name__}: {str(e)[:50]}...")
    
    print("🎯 Estos serán nuestros activos principales en el curso")
    print("📅 Nos vemos el 31 para comenzar la automatización!")

if __name__ == "__main__":
    analyze_multiple_assets()