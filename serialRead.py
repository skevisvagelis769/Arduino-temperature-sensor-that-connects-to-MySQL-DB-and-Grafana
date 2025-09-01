from serial.tools import list_ports
import serial 
import time 
import csv
import mysql.connector 
import os
test = os.system('ls /dev/ttyUSB* > port.txt')
f = open("port.txt")
ARDUINO_PORT = f.read().strip('\n')

cnx = mysql.connector.connect(user='root',password='8716',host='127.0.0.1',port=3307,database='temps')
cursor = cnx.cursor()

ports = list_ports.comports()
for port in ports : print(port) 
#ARDUINO_PORT = '/dev/ttyUSB1' #COM3

serialCom = serial.Serial(ARDUINO_PORT,9600)
serialCom.setDTR(False)
time.sleep(1)
serialCom.flushInput()
serialCom.setDTR(True)

kmax = 100
batch_values = []
batch_size=10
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
        batch_values.append((v0,v1))
        if len(batch_values)>=batch_size:
            
            add_temp = ("INSERT INTO temperatures" 
            "(temp,hum)"
            "VALUES(%s , %s)")
            cursor.executemany(add_temp,batch_values)
            cnx.commit()
            print("Batch sent!")
            batch_values.clear()
       # print("this is v0 "+str(v0)+"\n")
       # print("this is v1 "+str(v1))
       
        
    except Exception as e:
        print(str(e))

cursor.close()
cnx.close()
