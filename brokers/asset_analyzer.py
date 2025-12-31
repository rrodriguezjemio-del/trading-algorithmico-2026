# asset_analyzer.py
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
            # Si data['Close'] es un DataFrame (con MultiIndex), lo convertimos a Serie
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
                if first_price > 0:  # Evitar división por cero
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

# Versión MÁS SIMPLE y robusta
def analyze_assets_simple():
    """Versión simplificada que evita problemas de formato"""
    print("📊 ANÁLISIS SIMPLIFICADO DE ACTIVOS")
    print("=" * 50)
    
    assets = ["SPY", "MSTR", "BTC-USD", "QQQ", "AAPL"]
    
    for ticker in assets:
        try:
            # Usar Ticker en lugar de download para más control
            stock = yf.Ticker(ticker)
            
            # Obtener datos históricos
            hist = stock.history(period="1mo")
            
            if hist.empty:
                print(f"⚠️  {ticker}: Sin datos disponibles")
                continue
            
            # Obtener precios como arrays numpy (más seguro)
            close_prices = hist['Close'].values
            first_price = close_prices[0]
            current_price = close_prices[-1]
            
            # Calcular cambio
            change_pct = ((current_price - first_price) / first_price * 100) if first_price > 0 else 0
            
            # Obtener volumen promedio
            avg_volume = hist['Volume'].mean()
            
            # Obtener información adicional
            info = stock.info
            name = info.get('longName', ticker)
            
            print(f"🔹 {ticker} ({name[:30]})")
            print(f"   📈 Precio: ${current_price:8.2f}")
            print(f"   📊 Cambio: {change_pct:6.2f}%")
            print(f"   📦 Vol avg: {int(avg_volume):,}")
            print(f"   🏢 Sector: {info.get('sector', 'N/A')}")
            print()
            
        except Exception as e:
            print(f"❌ Error con {ticker}: {e}")
    
    print("✅ Análisis completado exitosamente")

# VERSIÓN PARA EL CURSO - MÁS COMPLETA
def analyze_for_course():
    """Análisis específico para nuestro curso de trading"""
    print("🎯 ACTIVOS PARA CURSO DE TRADING ALGORÍTMICO")
    print("=" * 60)
    
    assets = {
        "SPY": {"type": "ETF", "desc": "S&P 500 Index"},
        "MSTR": {"type": "Stock", "desc": "MicroStrategy (Bitcoin proxy)"},
        "BTC-USD": {"type": "Crypto", "desc": "Bitcoin USD"},
        "QQQ": {"type": "ETF", "desc": "NASDAQ 100"},
        "AAPL": {"type": "Stock", "desc": "Apple Inc."},
        "ETH-USD": {"type": "Crypto", "desc": "Ethereum USD"},
        "TSLA": {"type": "Stock", "desc": "Tesla Inc."}
    }
    
    results = []
    
    for ticker, info in assets.items():
        try:
            # Descarga robusta
            data = yf.download(ticker, period="1mo", progress=False)
            
            if data.empty:
                continue
            
            # Extraer precios de forma segura
            close_column = data['Close']
            if isinstance(close_column, pd.DataFrame):
                close_prices = close_column.iloc[:, 0]
            else:
                close_prices = close_column
            
            # Convertir a lista de floats
            prices = [float(x) for x in close_prices.values]
            
            if len(prices) < 2:
                continue
            
            # Calcular métricas
            current = prices[-1]
            change_1mo = ((current - prices[0]) / prices[0]) * 100
            
            # Calcular volatilidad (desviación estándar de retornos diarios)
            returns = np.diff(prices) / prices[:-1]
            volatility = np.std(returns) * np.sqrt(21) * 100  # Anualizada aproximada
            
            results.append({
                'Ticker': ticker,
                'Type': info['type'],
                'Current': current,
                'Change_1mo': change_1mo,
                'Volatility': volatility,
                'Description': info['desc']
            })
            
        except Exception as e:
            print(f"⚠️  Error procesando {ticker}: {e}")
    
    # Mostrar resultados en tabla
    if results:
        print("\n" + "="*60)
        print(f"{'TICKER':<8} {'TIPO':<8} {'PRECIO':<10} {'CAMBIO%':<10} {'VOLAT%':<10}")
        print("-"*60)
        
        for r in results:
            print(f"{r['Ticker']:<8} {r['Type']:<8} ${r['Current']:<9.2f} "
                  f"{r['Change_1mo']:<9.2f} {r['Volatility']:<9.2f}")
            print(f"  {r['Description']}")
        
        print("\n📊 RESUMEN:")
        print(f"• Total activos: {len(results)}")
        print(f"• Mejor rendimiento: {max(results, key=lambda x: x['Change_1mo'])['Ticker']}")
        print(f"• Más volátil: {max(results, key=lambda x: x['Volatility'])['Ticker']}")
        print(f"• Menos volátil: {min(results, key=lambda x: x['Volatility'])['Ticker']}")

if __name__ == "__main__":
    print("🔧 ELIGE UNA OPCIÓN:")
    print("1. Análisis básico")
    print("2. Análisis simplificado")
    print("3. Análisis completo para el curso")
    
    try:
        choice = int(input("Selecciona (1-3): "))
        
        if choice == 1:
            analyze_multiple_assets()
        elif choice == 2:
            analyze_assets_simple()
        elif choice == 3:
            analyze_for_course()
        else:
            print("Opción inválida. Ejecutando análisis completo...")
            analyze_for_course()
            
    except:
        # Si hay error, ejecutar el más robusto
        print("\n🔧 Ejecutando análisis completo automáticamente...")
        analyze_for_course()