# realtime_monitor_final.py - VERSIÓN CORREGIDA
import yfinance as yf
from datetime import datetime
import time
import os

def get_current_price(ticker):
    """Obtiene el último precio de un ticker."""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1d", interval="1m")
        if hist.empty:
            return None, None
        current_price = hist['Close'].iloc[-1]
        # Intentar obtener el precio de hace 5 minutos
        if len(hist) >= 6:
            price_5min_ago = hist['Close'].iloc[-6]
        else:
            price_5min_ago = None
        return current_price, price_5min_ago
    except Exception as e:
        print(f"Error obteniendo {ticker}: {e}")
        return None, None

def calculate_additional_metrics():
    """Calcula métricas adicionales interesantes"""
    print("\n📈 MÉTRICAS ADICIONALES:")
    print("-" * 40)
    
    try:
        # 1. Cambio porcentual del día
        mstr = yf.Ticker("MSTR")
        spy = yf.Ticker("SPY")
        
        mstr_hist = mstr.history(period="2d")
        spy_hist = spy.history(period="2d")
        
        if len(mstr_hist) >= 2 and len(spy_hist) >= 2:
            mstr_change = ((mstr_hist['Close'].iloc[-1] - mstr_hist['Close'].iloc[-2]) / mstr_hist['Close'].iloc[-2]) * 100
            spy_change = ((spy_hist['Close'].iloc[-1] - spy_hist['Close'].iloc[-2]) / spy_hist['Close'].iloc[-2]) * 100
            
            print(f"MSTR cambio diario: {mstr_change:+.2f}%")
            print(f"SPY cambio diario:  {spy_change:+.2f}%")
            
            # 2. Relativa fortaleza
            relative_strength = mstr_change - spy_change
            print(f"Fuerza relativa MSTR/SPY: {relative_strength:+.2f}%")
            
            if relative_strength > 0:
                print("📈 MSTR más fuerte que SPY hoy")
            else:
                print("📉 MSTR más débil que SPY hoy")
        
        # 3. Volatilidad comparada
        if len(mstr_hist) > 5 and len(spy_hist) > 5:
            mstr_vol = mstr_hist['Close'].pct_change().std() * 100
            spy_vol = spy_hist['Close'].pct_change().std() * 100
            print(f"\n📊 Volatilidad (5 días):")
            print(f"MSTR: {mstr_vol:.2f}%")
            print(f"SPY:  {spy_vol:.2f}%")
            if spy_vol != 0:
                print(f"Ratio volatilidad: {mstr_vol/spy_vol:.2f}x")
            else:
                print("Ratio volatilidad: N/A")
    except Exception as e:
        print(f"Error calculando métricas: {e}")

def monitor_mstr_spy():
    """Monitorea MSTR y SPY."""
    
    print("🎯 MONITOREO EN TIEMPO REAL: MSTR vs SPY")
    print("=" * 48)
    
    try:
        while True:
            # Obtener precios
            mstr_price, mstr_old = get_current_price("MSTR")
            spy_price, spy_old = get_current_price("SPY")
            
            # Limpiar pantalla
            os.system('cls' if os.name == 'nt' else 'clear')
            
            print("🎯 MONITOREO EN TIEMPO REAL: MSTR vs SPY")
            print("=" * 48)
            print(f"🕐 Última actualización: {datetime.now().strftime('%H:%M:%S')}")
            print("-" * 48)
            
            if mstr_price is not None:
                print(f"MSTR:   ${mstr_price:8.2f}")
            else:
                print("MSTR:   No disponible")
                
            if spy_price is not None:
                print(f"SPY:    ${spy_price:8.2f}")
            else:
                print("SPY:    No disponible")
            
            if mstr_price is not None and spy_price is not None and spy_price != 0:
                ratio = mstr_price / spy_price
                print(f"Ratio MSTR/SPY: {ratio:.4f}")
                
                # Mostrar tendencia si hay datos de hace 5 minutos
                if mstr_old is not None and spy_old is not None:
                    mstr_trend = "📈" if mstr_price > mstr_old else "📉"
                    spy_trend = "📈" if spy_price > spy_old else "📉"
                    print(f"Tendencia (5min): MSTR {mstr_trend} | SPY {spy_trend}")
                else:
                    print("Tendencia (5min): No disponible")
            
            print("=" * 48)
            
            # CALCULAR MÉTRICAS ADICIONALES CADA 30 SEGUNDOS
            calculate_additional_metrics()
            
            print("\n⏳ Actualizando en 30 segundos... (Ctrl+C para salir)")
            
            # Esperar 30 segundos
            time.sleep(30)
            
    except KeyboardInterrupt:
        print("\n✅ Monitoreo detenido.")

if __name__ == "__main__":
    monitor_mstr_spy()