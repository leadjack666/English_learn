import asyncio
import json

async def client():
    addr = input("请输入服务器地址（默认：127.0.0.1）: ") or "127.0.0.1"
    port = input("请输入服务器端口（默认：6767）: ") or "6767"
    reader, writer = await asyncio.open_connection(addr, int(port))
    send_msg = json.dumps({"type":"ready"}, ensure_ascii=False) + "\n"
    writer.write(send_msg.encode("utf-8"))
    await writer.drain()
    while True:
        data = await reader.readline()
        if not data:
            print("服务器已断开连接")
            break
        msg = json.loads(data.decode("utf-8").rstrip("\n"))
        print(f"收到服务器消息: {msg}")

if __name__ == "__main__":
    asyncio.run(client())