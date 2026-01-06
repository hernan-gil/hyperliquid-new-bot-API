import os
import time
import eth_account
from hyperliquid.utils import constants
from hyperliquid.exchange import Exchange
from hyperliquid.info import Info
from dotenv import load_dotenv
load_dotenv()
# --- CONFIGURACIÓN ---
# Reemplaza con tu clave privada (nunca la compartas públicamente)
PRIVATE_KEY = os.getenv("API_WALLET_PRIVATE_KEY")
# El activo con el que quieres tradear (HYPE, BTC, ETH, etc.)
COIN = "HYPE" 
# Tamaño de la operación (ajusta según el activo y tu balance)
SIZE = 22.0 

def ejecutar_trade():
    # 1. Autenticación
    account = eth_account.Account.from_key(PRIVATE_KEY)
    address = account.address
    print(f"Conectado con la billetera: {address}")

    # 2. Inicializar objetos de la API
    # Usamos MAINNET_API_URL (puedes usar TESTNET_API_URL para pruebas)
    info = Info(constants.MAINNET_API_URL, skip_ws=True)
    exchange = Exchange(account, constants.MAINNET_API_URL)

    # 3. Abrir Operación (Market Buy / Long)
    print(f"[*] Abriendo posición Long en {COIN} por un valor de {SIZE}...")
    # market_open(coin, is_buy, size, px, slippage)
    # px=None y slippage=0.01 (1%) para asegurar ejecución rápida
    res_open = exchange.market_open(COIN, True, SIZE, None, 0.01)
    
    if res_open["status"] == "ok":
        print("[OK] Operación abierta correctamente.")
        
        # 4. Esperar exactamente 1 minuto (60 segundos)
        print("[...] Manteniendo posición abierta por 60 segundos...")
        time.sleep(60)
        
        # 5. Cerrar Operación (Market Sell / Close)
        print(f"[*] Cerrando posición en {COIN}...")
        res_close = exchange.market_close(COIN)
        
        if res_close["status"] == "ok":
            print("[OK] Operación cerrada con éxito.")
        else:
            print(f"[Error] No se pudo cerrar: {res_close}")
    else:
        print(f"[Error] No se pudo abrir: {res_open}")

if __name__ == "__main__":
    ejecutar_trade()