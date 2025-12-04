import math


class Year:
    def __init__(self, year):
        self.year = year

    def isLeap(self):
        return (self.year % 4 == 0 and self.year % 100 != 0) or (self.year % 400 == 0)

class Month:
    DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    monthNames = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

    def __init__(self, month, year):
        self.monthName = self.monthNames[month-1]
        self.month = month
        self.year = Year(year)

    def getDays(self):
        if self.month == 2 and self.year.isLeap():
            return 29
        return self.DAYS_IN_MONTH[self.month - 1]

class Calendar:
    def __init__(self, _startDate, _endDate):
        self.startString = _startDate
        self.endString = _endDate

        startParse = self.parse_date(_startDate)
        endParse = self.parse_date(_endDate)

        self.events = []

        self.startYear = Year(startParse[0])
        self.startMonth = Month(startParse[1], self.startYear.year)
        self.startDay = startParse[2]
        self.endYear = Year(endParse[0])
        self.endMonth = Month(endParse[1], self.endYear)
        self.endDay = endParse[2]

        self.validateOrder()

    def validateOrder(self):
        if(self.startYear.year > self.endYear.year):
            raise ValueError("Start year must be before end year")
        elif(self.startYear.year == self.endYear.year):
            if(self.startMonth.month > self.endMonth.month):
                raise ValueError("Start month must be before end month")
            elif(self.startMonth.month == self.endMonth.month):
                if(self.startDay >= self.endDay):
                    raise ValueError("Start day must be before end day")
        if(self.startDay > self.startMonth.getDays()):
            raise ValueError("The start month doesn't have that many days")
        if (self.endDay > self.endMonth.getDays()):
            raise ValueError("The end month doesn't have that many days")

    def parse_date(self, _date):
        year, month, day = map(int, _date.split('-'))
        return (year, month, day)

    def getDoomsdayNumber(self, _year):
        #2000 Tuesday + years + leap years
        #2000 Tues,2100 Sun,2200 Fri,2300 Wed
        centuryNums = [2,0,5,3]
        leapYears = math.floor((_year%100)/4)
        centuryNum = centuryNums[math.floor((_year%400)/100)]
        doomsdayNumber = centuryNum + leapYears + (_year%100)
        return doomsdayNumber%7

    def getDayOfTheWeek(self, _date):
        tupleDate = self.parse_date(_date)
        doomNums =     [3, 0, 0, 4, 2, 6, 4, 1, 5, 3, 0, 5]
        if Year(tupleDate[0]).isLeap():
            doomNums = [4, 1, 0, 4, 2, 6, 4, 1, 5, 3, 0, 5] #only the first 2 values are different for a leap year
        doomsdayNum = self.getDoomsdayNumber(tupleDate[0]) #get the doomsday number from the year
        doomsdayMonth = doomNums[tupleDate[1]-1] #gets the month from the list
        dayNum = (doomsdayNum + (tupleDate[2]-doomsdayMonth))%7
        daysOfTheWeek = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        result = (dayNum, daysOfTheWeek[dayNum])
        return result

    def printMonth(self, _month, _year):
        dateTuple = self.parse_date(f"{_year}-{_month}-01")
        startingDay = self.getDayOfTheWeek(f"{_year}-{_month}-01")[0]
        startingIndex = 1 - startingDay
        dayArray = []
        for i in range(startingIndex, Month(dateTuple[1],dateTuple[0]).getDays() + 1):
            if i <= 0:
                dayArray.append("  ")
            else:
                dayArray.append(str(i))
        while len(dayArray) % 7 != 0:
            dayArray.append("  ")
        #print(dayArray)
        daysOfTheWeekPrint = "|Su|Mo|Tu|We|Th|Fr|Sa|"
        print(f"The Month of {Month(dateTuple[1],dateTuple[0]).monthName} {_year}")
        print(daysOfTheWeekPrint)
        weekIndex = 0
        for week in range(int(len(dayArray) / 7)):
            for day in range(7):
                if (len(dayArray[(week * 7) + day]) != 2):
                    dayArray[(week * 7) + day] = dayArray[(week * 7) + day] + " "
                print(f"|{dayArray[(week * 7) + day]}", end="")
            print("|")
        print()

    def generateCalendarText(self):
        print(f"Calendar from {self.startMonth.month}/{self.startYear.year} "
              f"to {self.endMonth.month}/{self.endYear.year}")
        print(
            f"Calendar from {self.startString} to {self.endString} with {self.getDayOfTheWeek(self.startString)[1]} the first")
        print()
        for year in range(self.startYear.year, self.endYear.year+1):
            if ((year == self.startYear.year) and (year == self.endYear.year)):
                for month in range(self.startMonth.month,self.endMonth.month+1):
                    month = str(month)
                    if (len(str(month)) != 2):
                        month = month + " "
                    self.printMonth(month,str(year))
            elif year == self.startYear.year:
                for month in range(self.startMonth.month,13):
                    month = str(month)
                    if (len(str(month)) != 2):
                        month = month + " "
                    self.printMonth(month,str(year))
            elif (year == self.endYear.year):
                for month in range(1,self.endMonth.month+1):
                    month = str(month)
                    if (len(str(month)) != 2):
                        month = month + " "
                    self.printMonth(month,str(year))
            else:
                for month in range(1,13):
                    month = str(month)
                    if (len(str(month)) != 2):
                        month = month + " "
                    self.printMonth(month,str(year))

    def generateArray(self):
        masterArray = []
        for year in range(self.startYear.year, self.endYear.year+1):
            if ((year == self.startYear.year) and (year == self.endYear.year)):
                for month in range(self.startMonth.month,self.endMonth.month+1):
                    if(month == self.startMonth.month) and (month == self.endMonth.month):
                        for day in range(self.startDay,self.endDay+1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.startMonth.month):
                        for day in range(self.startDay, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.endMonth.month):
                        for day in range(1,self.endDay+1):
                            masterArray.append(f"{year}-{month}-{day}")
                    else:
                        for day in range(1,Month(month,year).getDays()+1):
                            masterArray.append(f"{year}-{month}-{day}")
            elif year == self.startYear.year:
                for month in range(self.startMonth.month,13):
                    if (month == self.startMonth.month) and (month == self.endMonth.month):
                        for day in range(self.startDay, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.startMonth.month):
                        for day in range(self.startDay, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.endMonth.month):
                        for day in range(1, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    else:
                        for day in range(1, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
            elif (year == self.endYear.year):
                for month in range(1,self.endMonth.month+1):
                    if (month == self.startMonth.month) and (month == self.endMonth.month):
                        for day in range(self.startDay, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.startMonth.month):
                        for day in range(self.startDay, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.endMonth.month):
                        for day in range(1, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    else:
                        for day in range(1, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
            else:
                for month in range(1,13):
                    if (month == self.startMonth.month) and (month == self.endMonth.month):
                        for day in range(self.startDay, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.startMonth.month):
                        for day in range(self.startDay, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    elif (month == self.endMonth.month):
                        for day in range(1, self.endDay + 1):
                            masterArray.append(f"{year}-{month}-{day}")
                    else:
                        for day in range(1, Month(month, year).getDays() + 1):
                            masterArray.append(f"{year}-{month}-{day}")
        return masterArray
