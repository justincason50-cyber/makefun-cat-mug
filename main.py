import os, base64, data0,data1,data2,data3,data4
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png","wb") as f:
    f.write(base64.b64decode(data0.DATA+data1.DATA+data2.DATA+data3.DATA+data4.DATA))
