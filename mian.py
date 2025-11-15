import os,requests,win32api,json,psutil

def process_check(processname):
    #检查进程是否存在，存在返回1
    pl = psutil.pids()
    for pid in pl:
        if psutil.Process(pid).name() == processname:
            return 1
    else:
        return 0

def url_check(url):
    #检查URL
    try:
        r = requests.get(url, timeout=3, verify=False)
        if r.status_code == 200:
            print("运行中，无异常")
        else:
            msg = "http打印程序状态异常，重启程序"
            yun_push(msg)
            # 关闭程序
            os.system("taskkill /F /IM HttpPrinter.exe")
            # 启动程序
            win32api.ShellExecute(0,'open','C:\\HttpPrinter_latest\\HttpPrinter.exe','','',1)
    except:
        msg = "http打印程序状态异常，重启程序"
        yun_push(msg)
        # 关闭程序
        os.system("taskkill /f /im HttpPrinter.exe")
        # 启动程序
        win32api.ShellExecute(0,'open','C:\\HttpPrinter_latest\\HttpPrinter.exe','','',1)

def yun_push(content):
    #企业微信推送
    url = 'https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=用自己的'
    s = json.dumps({'msgtype': 'text', 'text': {"content": content}})
    print(requests.post(url, data=s).text)


if __name__ == '__main__':
    #检查进程是否存在
    #if(process_check("HttpPrinter.exe"))

    #检查URL
    url_check("http://10.0.0.1:1234/")
