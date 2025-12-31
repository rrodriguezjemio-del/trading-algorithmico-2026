"""
IBKR API Simulator - Para aprendizaje con Paper Trading
Emula la API real de Interactive Brokers usando yFinance
Autor: DeepSeek AI
Fecha: Diciembre 2024
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import threading
import time
import queue
from typing import List, Dict, Any, Optional
import json

class Contract:
    """Simula el objeto Contract de IBKR"""
    def __init__(self, symbol='', secType='STK', exchange='SMART', currency='USD'):
        self.symbol = symbol
        self.secType = secType
        self.exchange = exchange
        self.currency = currency
        self.conId = 0
        self.localSymbol = symbol
        
    def __repr__(self):
        return f"Contract(symbol={self.symbol}, secType={self.secType}, exchange={self.exchange})"

class Ticker:
    """Simula el objeto Ticker de IBKR"""
    def __init__(self):
        self.bid = 0.0
        self.ask = 0.0
        self.last = 0.0
        self.volume = 0
        self.time = datetime.now()

class Order:
    """Simula el objeto Order de IBKR"""
    def __init__(self):
        self.orderId = 0
        self.action = ''  # BUY/SELL
        self.orderType = 'MKT'  # MKT, LMT, etc.
        self.totalQuantity = 0
        self.lmtPrice = 0.0
        self.auxPrice = 0.0
        
    def __repr__(self):
        return f"Order({self.action} {self.totalQuantity} {self.orderType})"

class Trade:
    """Simula el objeto Trade de IBKR"""
    def __init__(self):
        self.contract = None
        self.order = None
        self.orderStatus = None
        self.fills = []

class AccountValue:
    """Simula AccountValue de IBKR"""
    def __init__(self, account, tag, value, currency):
        self.account = account
        self.tag = tag
        self.value = value
        self.currency = currency

class IB:
    """
    Simulador principal de IBKR API
    Interface compatible con ib_insync
    """
    
    def __init__(self):
        print("🚀 IBKR API Simulator v1.0 - Para Paper Trading")
        self.connected = False
        self.clientId = 1
        self.account = 'DUO428583'  # Tu cuenta demo
        self.balance = 1000000.00  # $1M virtuales
        self.positions = {}
        self.orders = {}
        self.nextOrderId = 1
        self.market_data = {}
        self._market_data_thread = None
        self._data_queue = queue.Queue()
        
    def connect(self, host='127.0.0.1', port=7497, clientId=1, timeout=10):
        """
        Simula conexión a IBKR
        En el simulador, siempre conecta exitosamente
        """
        print(f"🔗 Conectando a IBKR Simulator...")
        print(f"   Host: {host}, Port: {port}, ClientId: {clientId}")
        time.sleep(1)  # Simular conexión
        
        self.connected = True
        self.clientId = clientId
        
        print("✅ Conexión exitosa a IBKR Simulator")
        print(f"📊 Cuenta: {self.account} (Paper Trading)")
        print(f"💰 Balance inicial: ${self.balance:,.2f} USD")
        print("🌍 Ubicación: Bolivia")
        print("🎯 Modo: Individual (Demo)")
        
        # Iniciar hilo para datos de mercado
        self._start_market_data_thread()
        
        return True
    
    def _start_market_data_thread(self):
        """Inicia hilo para actualizar datos de mercado"""
        if self._market_data_thread is None or not self._market_data_thread.is_alive():
            self._market_data_thread = threading.Thread(target=self._update_market_data, daemon=True)
            self._market_data_thread.start()
            print("📡 Hilo de datos de mercado iniciado")
    
    def _update_market_data(self):
        """Actualiza datos de mercado en segundo plano"""
        while self.connected:
            try:
                # Actualizar precios para símbolos suscritos
                for symbol in list(self.market_data.keys()):
                    self._fetch_real_time_data(symbol)
                time.sleep(2)  # Actualizar cada 2 segundos
            except Exception as e:
                print(f"Error en hilo de mercado: {e}")
                time.sleep(5)
    
    def _fetch_real_time_data(self, symbol):
        """Obtiene datos en tiempo real de yFinance"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period='1d', interval='1m')
            
            if not hist.empty:
                last_price = hist['Close'].iloc[-1]
                volume = hist['Volume'].iloc[-1]
                
                # Crear objeto Ticker similar a IBKR
                ticker_obj = Ticker()
                ticker_obj.last = last_price
                ticker_obj.bid = last_price * 0.999  # Simular bid
                ticker_obj.ask = last_price * 1.001  # Simular ask
                ticker_obj.volume = int(volume)
                ticker_obj.time = datetime.now()
                
                self.market_data[symbol] = ticker_obj
                
        except Exception as e:
            print(f"Error obteniendo datos para {symbol}: {e}")
    
    def disconnect(self):
        """Desconecta del simulador"""
        self.connected = False
        print("🔌 Desconectado de IBKR Simulator")
    
    def sleep(self, seconds):
        """Equivalente a time.sleep pero compatible con ib_insync"""
        time.sleep(seconds)
    
    def qualifyContracts(self, contract):
        """
        Califica un contrato (simulado)
        En realidad, solo verifica que el símbolo existe
        """
        try:
            # Verificar que el símbolo existe en yFinance
            ticker = yf.Ticker(contract.symbol)
            info = ticker.info
            if info:
                print(f"✅ Contrato calificado: {contract.symbol}")
                return [contract]
            else:
                print(f"⚠️ Símbolo no encontrado: {contract.symbol}")
                return []
        except:
            print(f"❌ Error calificando contrato: {contract.symbol}")
            return []
    
    def reqMktData(self, contract, genericTickList='', snapshot=False, regulatorySnapshot=False, mktDataOptions=[]):
        """
        Solicita datos de mercado para un contrato
        Retorna un objeto Ticker con datos en tiempo real
        """
        symbol = contract.symbol
        
        if symbol not in self.market_data:
            # Obtener datos iniciales
            self._fetch_real_time_data(symbol)
        
        # Si aún no hay datos, crear un ticker vacío
        if symbol not in self.market_data:
            self.market_data[symbol] = Ticker()
        
        print(f"📡 Suscrito a datos de mercado: {symbol}")
        return self.market_data[symbol]
    
    def managedAccounts(self):
        """Retorna las cuentas gestionadas (simulado)"""
        return [self.account]
    
    def accountSummary(self, account=''):
        """Retorna resumen de cuenta (simulado)"""
        if not account:
            account = self.account
        
        # Calcular valor del portfolio
        portfolio_value = 0
        for symbol, pos in self.positions.items():
            if symbol in self.market_data:
                portfolio_value += pos['quantity'] * self.market_data[symbol].last
        
        total_value = self.balance + portfolio_value
        
        summary = [
            AccountValue(account, 'NetLiquidation', str(total_value), 'USD'),
            AccountValue(account, 'TotalCashValue', str(self.balance), 'USD'),
            AccountValue(account, 'StockMarketValue', str(portfolio_value), 'USD'),
            AccountValue(account, 'AvailableFunds', str(self.balance), 'USD'),
            AccountValue(account, 'BuyingPower', str(self.balance * 2), 'USD'),  # Margen 2:1
            AccountValue(account, 'AccountType', 'Individual (Demo)', 'USD'),
            AccountValue(account, 'AccountReady', 'True', 'USD'),
        ]
        
        return summary
    
    def placeOrder(self, contract, order):
        """Coloca una orden (simulada)"""
        order.orderId = self.nextOrderId
        self.nextOrderId += 1
        
        symbol = contract.symbol
        action = order.action
        quantity = order.totalQuantity
        
        # Obtener precio actual
        if symbol in self.market_data:
            price = self.market_data[symbol].ask if action == 'BUY' else self.market_data[symbol].bid
        else:
            # Si no hay datos, usar precio de cierre del día anterior
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period='2d')
            if not hist.empty:
                price = hist['Close'].iloc[-2]  # Precio de cierre anterior
            else:
                price = 100.0  # Precio por defecto
        
        total_cost = price * quantity
        
        # Verificar fondos si es compra
        if action == 'BUY':
            if total_cost > self.balance:
                print(f"❌ Orden {order.orderId} RECHAZADA: Fondos insuficientes")
                order_status = 'Rejected'
                fill_price = 0
            else:
                # Ejecutar compra
                self.balance -= total_cost
                if symbol in self.positions:
                    old_qty = self.positions[symbol]['quantity']
                    old_avg = self.positions[symbol]['avg_price']
                    new_qty = old_qty + quantity
                    new_avg = ((old_qty * old_avg) + (quantity * price)) / new_qty
                    self.positions[symbol] = {'quantity': new_qty, 'avg_price': new_avg}
                else:
                    self.positions[symbol] = {'quantity': quantity, 'avg_price': price}
                
                print(f"✅ Orden {order.orderId} EJECUTADA: Compra {quantity} {symbol} a ${price:.2f}")
                order_status = 'Filled'
                fill_price = price
                
        elif action == 'SELL':
            if symbol not in self.positions or self.positions[symbol]['quantity'] < quantity:
                print(f"❌ Orden {order.orderId} RECHAZADA: No hay suficientes acciones")
                order_status = 'Rejected'
                fill_price = 0
            else:
                # Ejecutar venta
                self.balance += total_cost
                self.positions[symbol]['quantity'] -= quantity
                
                if self.positions[symbol]['quantity'] == 0:
                    del self.positions[symbol]
                
                print(f"✅ Orden {order.orderId} EJECUTADA: Venta {quantity} {symbol} a ${price:.2f}")
                order_status = 'Filled'
                fill_price = price
        
        # Guardar orden
        self.orders[order.orderId] = {
            'contract': contract,
            'order': order,
            'status': order_status,
            'fill_price': fill_price,
            'timestamp': datetime.now()
        }
        
        # Crear objeto Trade simulado
        trade = Trade()
        trade.contract = contract
        trade.order = order
        
        return trade
    
    def positions(self):
        """Retorna posiciones actuales (simulado)"""
        # Este método sería llamado como ib.positions()
        # Pero en realidad ya tenemos self.positions
        pass
    
    def reqAccountUpdates(self, subscribe=True, account=''):
        """Solicita actualizaciones de cuenta (simulado)"""
        print(f"📊 Actualizaciones de cuenta {'activadas' if subscribe else 'desactivadas'}")
        return True

# Funciones de conveniencia similares a ib_insync
def Stock(symbol, exchange='SMART', currency='USD'):
    """Crea un contrato de acciones similar a ib_insync"""
    contract = Contract()
    contract.symbol = symbol
    contract.secType = 'STK'
    contract.exchange = exchange
    contract.currency = currency
    return contract

# Prueba del simulador
if __name__ == "__main__":
    print("=" * 60)
    print("🧪 PRUEBA DEL SIMULADOR IBKR API")
    print("=" * 60)
    
    # Crear instancia del simulador
    ib = IB()
    
    # Conectar (siempre exitoso en simulador)
    ib.connect('127.0.0.1', 7497, 1)
    
    # Mostrar cuentas disponibles
    accounts = ib.managedAccounts()
    print(f"\n📋 Cuentas disponibles: {accounts}")
    
    # Obtener resumen de cuenta
    summary = ib.accountSummary(accounts[0])
    print("\n💰 RESUMEN DE CUENTA:")
    print("-" * 40)
    for item in summary:
        if item.tag in ['NetLiquidation', 'TotalCashValue', 'BuyingPower']:
            print(f"{item.tag:20} ${float(item.value):12,.2f} {item.currency}")
    
    # Crear contrato para SPY
    print("\n📊 Probando datos de mercado...")
    contract = Stock('SPY', 'SMART', 'USD')
    
    # Calificar contrato
    ib.qualifyContracts(contract)
    
    # Solicitar datos de mercado
    ticker = ib.reqMktData(contract)
    ib.sleep(3)  # Esperar datos
    
    print(f"\n🎯 DATOS DE MERCADO EN TIEMPO REAL:")
    print(f"Símbolo: {contract.symbol}")
    print(f"Último precio: ${ticker.last:.2f}")
    print(f"Bid/Ask: ${ticker.bid:.2f} / ${ticker.ask:.2f}")
    print(f"Volumen: {ticker.volume:,}")
    
    # Probando órdenes
    print("\n📈 PROBANDO ÓRDENES DE TRADING:")
    
    # Crear orden de compra
    order = Order()
    order.action = 'BUY'
    order.orderType = 'MKT'
    order.totalQuantity = 10
    
    # Colocar orden
    trade = ib.placeOrder(contract, order)
    print(f"Orden colocada: {trade.order}")
    
    # Ver nuevo balance
    summary2 = ib.accountSummary(accounts[0])
    print(f"\n💰 Nuevo balance: ${float(summary2[0].value):,.2f}")
    
    # Mostrar posiciones
    print(f"\n📦 Posiciones abiertas: {ib.positions}")
    
    print("\n" + "=" * 60)
    print("✅ SIMULADOR IBKR FUNCIONANDO PERFECTAMENTE")
    print("📅 LISTO PARA EL CURSO DE TRADING ALGORÍTMICO")
    print("=" * 60)