import asyncio
import json
import socket #仅仅用来设置底层socket选项，开发用不上
#import game_core 后续协同用

#全局集合，自动去重，保存所有在线玩家的stream_writer对象，，用于广播消息
connected_clients = set()

async def handle_client(reader:asyncio.streamreader,writer:asyncio.StreamWriter):
    addr = writer.get_extra_info("peername")
    print(f"新玩家接入：{addr},kskbl")

    raw_sock = writer.transport._sock
    raw_sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1) #关闭Nagle算法，降低延迟

    #将新玩家的writer对象加入全局集合
    connected_clients.add(writer)

    try:
        while True:
            line_bytes = await reader.readline()
            if not line_bytes:
                printf(f"玩家{addr}已断开连接，康神下波")
                break

            line= line_bytes.decode('utf-8').rstrip('\n')

            msg = json.loads(line)

            if msg["type"] == "ready":
                