import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List
from crypto_agent import crypto_agent

app = FastAPI(
    title="WhaleRadar AI 🐋🛰️",
    description="Autonomous On-Chain Agent for Whale Wallet Tracking & Smart Money Analytics",
    version="1.0.0"
)

# Схема транзакции в блокчейне
class BlockchainTx(BaseModel):
    tx_hash: str
    from_address: str
    to_address: str
    value_eth: float
    platform: str

# Схема запроса к нашему ИИ
class WalletAnalysisRequest(BaseModel):
    wallet_address: str
    recent_transactions: List[BlockchainTx]

# Главная страница с крутым веб-дизайном
@app.get("/", response_class=HTMLResponse)
async def get_frontend():
    template_path = os.path.join("templates", "index.html")
    if not os.path.exists(template_path):
        return "<h1>Error: templates/index.html not found. Check your file structure.</h1>"
    with open(template_path, "r", encoding="utf-8") as file:
        return file.read()

@app.post("/analyze-wallet")
async def analyze_wallet_endpoint(request: WalletAnalysisRequest):
    """Эндпоинт для отправки крипто-кошелька на аудит искусственному интеллекту"""
    if not request.wallet_address.startswith("0x") or len(request.wallet_address) != 42:
        raise HTTPException(status_code=400, detail="Invalid Ethereum address format.")
    
    try:
        tx_list = [tx.model_dump() for tx in request.recent_transactions]
        report = crypto_agent.analyze_wallet(request.wallet_address, tx_list)
        return {
            "monitored_whale": request.wallet_address,
            "transactions_scanned": len(tx_list),
            "whale_radar_analysis": report
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)