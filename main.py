import solo as sl

if __name__ == "__main__":

    is_online = input("输入0为在线模式，输入1为离线模式：")
    if is_online == "0":
        print("在线模式暂未开放，敬请期待！")
        exit(0)
    elif is_online == "1":
        try:
            raise SystemExit(sl.run())
        except KeyboardInterrupt:
            print("\n用户中断程序，已退出。")
            exit(0)