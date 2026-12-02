import asyncio
import json
import socket #仅仅用来设置底层socket选项，开发用不上
#import game_core 后续协同用

#全局集合，自动去重，保存所有在线玩家的stream_writer对象，，用于广播消息
connected_clients = set()

async def handle_client(reader:asyncio.StreamReader,writer:asyncio.StreamWriter):
    addr = writer.get_extra_info("peername")
    print(f"新玩家接入：{addr},kskbl")

    raw_sock = writer.get_extra_info("socket")
    if raw_sock is not None:
        raw_sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1) #关闭Nagle算法，降低延迟

    #将新玩家的writer对象加入全局集合
    connected_clients.add(writer)

    try:
        while True:
            line_bytes = await reader.readline()
            if not line_bytes:
                print(f"玩家{addr}已断开连接，康神下波")
                break

            line= line_bytes.decode('utf-8').rstrip('\n')

            msg = json.loads(line)

            if msg["type"] == "ready":
                resp = {"type":"notify","txt":"已就绪，等待对手"}
                
            else:
                resp = {"type":"notify","txt":"未知消息类型"}
                

            send_data = json.dumps(resp,ensure_ascii=False) + "\n"
            writer.write(data=send_data.encode("utf-8"))
            await writer.drain()

    except Exception as e :
        print(f"连接异常，康神掉线，{addr}:{e}")
    finally:
        if writer in connected_clients:
            connected_clients.remove(writer)
        writer.close()
        await writer.wait_closed()
        print(f"玩家{addr}已断开连接，康神下波")

async def main_server():
    server = await asyncio.start_server(
        handle_client,
        host="0.0.0.0",
        port=6767
    )

    addrs = ', '.join(str(sock.getsockname()) for sock in server.sockets)
    print(f"服务器已启动，监听地址：{addrs}")
    print("等待玩家接入，康神上波")

    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main_server())                