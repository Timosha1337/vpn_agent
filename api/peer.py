
from typing import Union
import subprocess
from pydantic import BaseModel
import logging 
from fastapi import APIRouter, Depends
import aud

file_log = logging.FileHandler("tech.log")
console_out = logging.StreamHandler()
logging.basicConfig(handlers=(file_log, console_out), level=logging.DEBUG)

peer_router = APIRouter(
    dependencies=[Depends(aud.verify_token)]
)

class Peer(BaseModel):
    # PublicKey
    publick_key: str
    # AllowedIPs
    ip:str

@peer_router.post("/peer")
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
@peer_router.delete("/peer")
def delete_peer(peer: Peer):  
    logging.info("Удаляем peer в конфиг")
    result =subprocess.run(["wg","set","wg0", "peer", peer.publick_key, "remove"])
    if result.returncode == 0:
        logging.info("Всё четко")
    else:
        logging.error(result.stderr)
    return {result.returncode}

@peer_router.get("/peers")
def all_peers():
    return {"ok"}

@peer_router.get("/healt")
def vpn_healt():
    return {"ok"}