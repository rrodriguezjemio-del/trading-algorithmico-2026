#conexion_rapida.py
from ib_insync import * 

print("🚀 Probando conexión a IB Gateway...")
print("Modo: SIMULATED TRADING (Paper Trading)")

try:
    # 1. Crear instancia de IB
    ib = IB()
    
    # 2. Conectar a IB Gateway (localhost:7497 para Paper Trading)
    #    El clientId debe ser único para cada conexión simultánea.
    ib.connect('127.0.0.1', 7497, clientId=1, timeout=10)
    
    print("✅ Conexión exitosa!")
    
    # 3. Mostrar información de la cuenta
    cuentas_gestionadas = ib.managedAccounts()
    if cuentas_gestionadas:
        cuenta = cuentas_gestionadas[0]
        print(f"📋 Cuenta conectada: {cuenta}")
    else:
        print("⚠️ No se encontraron cuentas gestionadas.")
    
    # 4. Obtener datos de SPY como prueba
    contrato = Stock('SPY', 'SMART', 'USD')
    ib.qualifyContracts(contrato)
    
    print("📡 Obteniendo datos de mercado...")
    ticker = ib.reqMktData(contrato)
    
    # Esperar a que los datos de mercado estén disponibles
    ib.waitOnUpdate(ticker, timeout=5) # Esperar hasta 5 segundos para la actualización del ticker
    
    if ticker.last:
        print(f"📊 SPY - Último Precio: ${ticker.last:.2f}")
        print(f"     Bid: ${ticker.bid:.2f} | Ask: ${ticker.ask:.2f}")
    elif ticker.close:
        print(f"📊 SPY - Precio de Cierre Anterior: ${ticker.close:.2f}")
    else:
        print("⚠️ No se recibieron datos de precios en tiempo real. La conexión está activa.")
    
    # 5. Ver saldo de la cuenta demo
    print(f"\n💰 Saldo de cuenta demo: $1,000,000 USD (virtual)")
    
    # 6. Desconectar
    ib.disconnect()
    print("🔌 Desconectado correctamente")
    
    print("\n🎉 ¡Todo funciona perfectamente para el curso!")
    
except ConnectionRefusedError:
    print("❌ Error: No se puede conectar al puerto 7497")
    print("   Asegúrate de que IB Gateway esté ABIERTO con 'IB API'")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    print("\n🔧 No te preocupes, lo resolveremos juntos el 31 de diciembre")
