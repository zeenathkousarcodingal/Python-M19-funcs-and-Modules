import random
import time

def getRandomDate(startDate,endDate):
    print("Printing ramdom date between",startDate,"and",endDate)
    ramdomGenerator=random.random()
    dateFormat='%m/%d/%Y'
    
    startTime=time.mktime(time.strptime(startDate,dateFormat))
    endTime=time.mktime(time.strptime(endDate,dateFormat))
    
    randomTime=startTime+ramdomGenerator*(endTime-startTime)
    randomDate=time.strptime(dateFormat,time.localtime(randomTime))
    return randomDate

print("RandomDate =" ,getRandomDate("1/1/2016","12/12/2018"))