import itchat
import tkinter as tk
from tkinter import filedialog
import traceback
from tqdm import tqdm
import time

def main():
    try:
        # 打印库版本信息
        print(f"itchat 版本: {itchat.__version__}")
        
        # 环节1：实现微信扫码登录（使用itchat-uos）
        print("\n环节1：正在登录微信，请扫码...")
        print("请使用微信扫描下方的二维码，然后点击'登录'")
        itchat.auto_login(hotReload=False, enableCmdQR=2, loginCallback=lambda: print("登录回调触发"))
        print("登录成功！")
        
        # 环节2：获取所有好友的昵称
        print("\n环节2：正在获取好友列表...")
        friends = itchat.get_friends(update=True)
        print(f"好友列表长度: {len(friends)}")
        
        print("正在提取好友昵称...")
        nicknames = []
        total_friends = len(friends) - 1  # 减去自己
        
        # 使用tqdm显示提取进度
        with tqdm(total=total_friends, desc="提取昵称", unit="个") as pbar:
            for friend in friends[1:]:  # 排除自己
                nicknames.append(friend['NickName'])
                pbar.update(1)
                time.sleep(0.01)  # 避免过快，让进度条显示更清晰
        
        if not nicknames:
            print("未获取到好友昵称，请检查网络连接或登录状态。")
            return
        
        print(f"\n成功获取 {len(nicknames)} 个好友昵称！")
        print(f"前5个好友昵称: {nicknames[:5]}")
        
        # 环节3：弹出"保存文件"的对话框
        print("\n环节3：请选择保存文件的路径...")
        root = tk.Tk()
        root.withdraw()
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("文本文档", "*.txt"), ("所有文件", "*.*")],
            title="保存微信好友昵称",
            initialfile="微信好友昵称列表"
        )
        
        print(f"用户选择的文件路径: {file_path}")
        
        # 环节4：将昵称保存为TXT文件
        if file_path:
            print(f"\n环节4：正在保存到文件：{file_path}")
            print("使用UTF-8编码保存文件...")
            
            # 使用tqdm显示保存进度
            with open(file_path, 'w', encoding='utf-8-sig', errors='replace') as f:
                with tqdm(total=len(nicknames), desc="保存进度", unit="个") as pbar:
                    for nickname in nicknames:
                        # 清理昵称，移除多余的空白字符
                        clean_nickname = nickname.strip()
                        # 写入清理后的昵称，确保每行只一个昵称
                        f.write(clean_nickname + '\n')
                        pbar.update(1)
                        time.sleep(0.01)  # 避免过快，让进度条显示更清晰
            
            print(f"保存成功！共保存 {len(nicknames)} 个好友昵称到文件。")
            print(f"文件路径：{file_path}")
            print(f"编码格式：UTF-8 (带BOM)")
            print(f"格式：每行仅一个好友昵称，无多余空白字符")
        else:
            print("用户取消了保存操作。")
            
    except Exception as e:
        print(f"\n发生错误：{e}")
        print("错误详细信息：")
        traceback.print_exc()
    finally:
        # 环节5：安全退出与异常处理
        try:
            print("\n环节5：正在退出微信登录...")
            itchat.logout()
            print("已退出微信登录。")
        except Exception as e:
            print(f"退出登录时发生错误：{e}")
            traceback.print_exc()

if __name__ == "__main__":
    main()
