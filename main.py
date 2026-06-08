from typing import Union
import subprocess
from fastapi import FastAPI
from pydantic import BaseModel
import logging 

file_log = logging.FileHandler("tech.log")
console_out = logging.StreamHandler()
logging.basicConfig(handlers=(file_log, console_out), level=logging.DEBUG)
app = FastAPI()
class Peer(BaseModel):
    # PublicKey
    publick_key: str
    # AllowedIPs
    ip:str

@app.post("/peer")
def create_peer(peer: Peer):
    logging.info("Добавляем нового peer в конфиг")
    result =subprocess.run(["wg","set","wg0", "peer", peer.publick_key, "allowed-ips", peer.ip])
    if result.returncode == 0:
        logging.info("Всё четко")
    else:
        logging.error(result.stderr)
    print(result.stderr)
    return {result.returncode}

#добавить пересборку wg.conf для обновления файла конфигурации
@app.delete("/peer")
def delete_peer(peer: Peer):  
    logging.info("Удаляем peer в конфиг")
    result =subprocess.run(["wg","set","wg0", "peer", peer.publick_key, "remove"])
    if result.returncode == 0:
        logging.info("Всё четко")
    else:
        logging.error(result.stderr)
    return {result.returncode}

@app.get("/peers")
def all_peers():
    return {"ok"}

@app.get("/healt")
def vpn_healt():
    return {"ok"}