from serial.tools import list_ports
import serial 
import time 
import csv
import mysql.connector 

cnx = mysql.connector.connect(user='root',password='0941',host='127.0.0.1',database='temps')
cursor = cnx.cursor()

ports = list_ports.comports()
for port in ports : print(port) 

serialCom = serial.Serial('COM3',9600)
serialCom.setDTR(False)
time.sleep(1)
serialCom.flushInput()
serialCom.setDTR(True)

kmax = 1000

for k in range(kmax):
    try:
        s_bytes = serialCom.readline()
        decoded_bytes = s_bytes.decode("utf-8").strip('\r\n')
        #print(decoded_bytes)
       # if k == 0:
        #    values=decoded_bytes.split(",")
       # else:
        values = [float(x) for x in decoded_bytes.split()]
        print(values)
        v0 = values[0]
        v1=values[1]
        

       # print("this is v0 "+str(v0)+"\n")
       # print("this is v1 "+str(v1))
        add_temp = ("INSERT INTO temperatures" 
        "(tmp,hum)"
        "VALUES(%s , %s)")
        cursor.execute(add_temp,(v0,v1))
        cnx.commit()
        
    except:
        print("oopsie daisy")

cursor.close()
cnx.close()